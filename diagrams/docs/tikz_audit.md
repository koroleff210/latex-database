# TikZ Physics Diagram Library Audit

## 1. Existing Macros and Their Functions

### cp-primitives-mechanics.tex
- **\cpBlock**: Draws a rectangular block with configurable width, height, label, and label position (center, left, right, top, bottom, center-left, center-right).
- **\cpMass**: Draws a mass block (rectangle) with label and position options.
- **\cpPointMass**: Draws a small filled circle representing a point mass, with optional label.
- **\cpPulley**: Draws a pulley as a circle with a central dot and optional label above.
- **\cpStringSegment**: Draws a straight line segment representing a string, with optional label at midway.
- **\cpSpring**: Draws a spring using a zigzag decoration between two points, with optional label.
- **\cpIncline**: Draws an inclined plane with ground lines and an optional angle arc with label.
- **\cpForceArrow**: Draws an arrow representing a force vector from a point in a given direction, with label positioned perpendicular to the arrow (direction + 90 degrees).
- **\cpGroundLine**: Draws a horizontal ground line segment.

### cp-systems-mechanics.tex
- **\cpBlockOnFloor**: Composed diagram showing a block on the floor with selectable forces (weight, normal, applied, friction) applied at configurable positions (center or side).
- **\cpBlockOnSlope**: Composed diagram of a block on an incline with forces, including component axes option.
- **\cpTwoMassPulleySystem**: Hard-coded two-mass pulley system with strings, masses, and optional acceleration/speed arrows, with stagger logic for overlapping masses.
- **\cpFreeBodyDiagramBlock**: Free body diagram for a block with selectable forces (weight, normal, tension, friction, applied).

### cp-circuits.tex
- **cpCircuitDiagram**: Environment for circuit diagrams with default settings.
- **\cpCircuitWire**: Draws a straight wire between two points.
- **\cpCircuitNode**: Draws a filled circle node with optional label.
- **\cpCircuitJunction**: Alias for \cpCircuitNode.
- **\cpResistor**: Draws a resistor as a rectangle with connecting wires on both sides, horizontal or vertical orientation, with label.
- **\cpCircuitResistor**: Alias for \cpResistor.
- **\cpBattery**: Draws a battery with two parallel plates (long and short), wires, and +/- labels, with orientation option.
- **\cpCircuitBattery**: Alias for \cpBattery.
- **\cpCurrentArrow**: Draws a straight arrow for current with label positioned perpendicular (direction + 90 degrees).
- **\cpCircuitCurrent**: Alias for \cpCurrentArrow.
- **\cpCircuitSimpleLoop**: Hard-coded simple loop circuit with resistor, battery, and current arrow.
- **\cpCircuitRectangularNetwork**: Hard-coded rectangular network with multiple resistors, batteries, and current arrows.

### cp-fields-markers.tex
- **\cpFieldMarkerRegion**: Draws a rectangular region with a grid of markers (dots or crosses), optional boundary and label.
- **\cpFieldDotRegion**: Draws dot markers in a region.
- **\cpFieldCrossRegion**: Draws cross markers in a region.

## 2. Problems in the Current Mechanics Vector/Force-Label System
- **Label Positioning**: In \cpForceArrow, labels are always placed at `direction + 90` degrees from the arrow midpoint. This can result in labels appearing on the "wrong" side or overlapping with other elements, especially for arrows at various angles. The positioning does not account for diagram layout or user preference for label side.
- **Offset Calculation**: The label offset includes a factor `4*abs(sin(direction))`, which adjusts based on direction but may not provide consistent spacing or readability.
- **No Bend or Path Following**: Force arrows are straight lines; there is no support for curved arrows or labels that follow the arrow path.

## 3. Problems in Current Circuit Geometry
- **Resistor Connector Geometry**: Wires appear to enter the resistor body directly. In \cpResistor, the wires connect to the edges of the rectangle, but visually, the rectangle represents the resistor body, so wires should connect to the resistor without overlapping the body. The gap (\cpCircuitResistorGap) is used, but the drawing still shows wires entering the body.
- **Battery Plus Side**: The option `plus side` exists but is not implemented. In \cpBattery, the + and - labels are hardcoded based on orientation (e.g., for vertical, + on the right of the long plate), ignoring the `plus side` parameter.
- **Current Arrows**: Current arrows are straight lines with labels at direction + 90, similar to force arrows. No support for curved paths, bends, or offsets along wires.

## 4. Places Where Options Exist But Are Not Fully Implemented
- **Battery Plus Side**: The key `/cp/circuit/battery/plus side` is defined and stored in \cpCircuitBatteryPlusSide, but the drawing code does not use this value. It always places + on the long plate side.
- **Force Label Position**: \cpForceArrow has `label position` (default 0.5) and `label offset`, but the position is fixed at midway, and offset is calculated dynamically without full user control.
- **Circuit Label Offsets**: Various label offsets are defined but may not be consistently applied or user-configurable in all contexts.

## 5. Hard-Coded Composed Diagrams That Should Be Rebuilt from Primitives
- **\cpCircuitSimpleLoop**: Entirely hard-coded with direct \draw commands for wires, resistor rectangle, battery lines, and current arrow. Should be composed from \cpResistor, \cpBattery, \cpCircuitWire, etc.
- **\cpCircuitRectangularNetwork**: Highly hard-coded with many direct draws. Includes multiple resistors, batteries, wires, nodes, and currents. Should be refactored into reusable components.
- **Systems in cp-systems-mechanics.tex**: Diagrams like \cpBlockOnFloor and \cpBlockOnSlope are composed from primitives but are monolithic macros. While functional, they could be more modular if forces were applied via separate commands rather than all-in-one.

## 6. Recommended Repair Order
1. **Fix Force and Current Label Positioning**: Update \cpForceArrow and \cpCurrentArrow to allow configurable label side (left/right of arrow) and better offset handling. Consider adding options for curved labels or path-following.
2. **Fix Resistor Geometry**: Adjust \cpResistor to ensure wires connect to the resistor without entering the body visually. Possibly add connector points or adjust the rectangle drawing.
3. **Implement Battery Plus Side**: Modify \cpBattery to respect the `plus side` option, allowing users to specify which side has the positive terminal.
4. **Refactor Hard-Coded Circuits**: Break down \cpCircuitSimpleLoop and \cpCircuitRectangularNetwork into compositions of primitives. Create higher-level macros for common circuit patterns if needed.
5. **Enhance Current Arrows**: Add support for bent or curved current arrows that can follow wire paths, with better label positioning.
6. **Modularize Systems Diagrams**: Refactor systems macros to allow more flexible composition, e.g., separate force application from diagram setup.
7. **Add Missing Primitives**: Consider adding more basic components like capacitors, inductors, switches, etc., to enable more complex circuit compositions.
8. **Improve Label Handling**: Standardize label positioning across all macros, perhaps with a common system for anchor and offset.</content>
<parameter name="filePath">c:\Users\korol\OneDrive\Desktop\canonical-physics-workspace\diagrams\docs\tikz_audit.md