# Circuit Style Targets for `cp-circuits-v2.tex`

This document defines the target design and architecture for `cp-circuits-v2.tex`.
It uses the current `cp-circuits.tex` implementation and the `gallery-all.pdf` examples as the baseline, but does not change those files.

## Goal

Support a modern circuit diagram API with:

- clean dark wires and components
- optional semantic accent color
- visible nodes for potential points
- current arrows outside wires, with smooth curved or offset arrows
- labels placed outside components, not on top of wires
- explicit battery polarity control
- named circuit nodes
- components drawn between two named points
- worksheet print mode and color mode

## Current problems in `cp-circuits.tex`

1. Hard-coded composed diagrams
   - `\cpCircuitSimpleLoop` and `\cpCircuitRectangularNetwork` are built from concrete coordinates and raw draw commands.
   - This makes them brittle, hard to reuse, and difficult to adapt for new layout or wire routing rules.

2. Resistor geometry concerns
   - The current resistor is a simple filled rectangle rather than a more electrically familiar zig-zag or stylized symbol.
   - Resistor label placement is static and anchored too close to the component body.
   - Length, height, and gap are hard-coded with limited semantic control.

3. Battery plus side not fully implemented
   - The battery primitive draws plus/minus plates, but polarity control is limited and inconsistent.
   - `plus side` exists, but the implementation only covers fixed glyph placement rather than a full named polarity API.
   - There is no clean mechanism for explicit positive and negative terminal labels on arbitrary battery orientation.

4. Current arrows are straight and not path-aware
   - `\cpCurrentArrow` is defined by `from`, `direction`, and `length` rather than following a routed wire.
   - Current arrow labels are placed with a fixed offset and do not consider nearby geometry.
   - This leads to collisions with wires, components, and node labels.

5. Node labels and current labels can collide
   - Nodes are drawn and labeled using direct anchor positions, which can overlap in compact layouts.
   - Current labels are centered on arrow segments without segment-aware placement.
   - The lack of named nodes means label placement depends on coordinates rather than semantic wire structure.

## Target visual rules

### Wire style

- Wires should be clean, dark, and consistent.
- Default wire color should be a high-contrast black or dark gray for print mode.
- In color mode, wires remain dark while accent color is reserved for active paths and semantic highlights.
- Wire thickness should be uniform and not overwhelm component symbols.

### Resistor style

- Resistors should use a distinct electrical symbol with a clear center gap for label placement.
- Component outlines should be visible and not filled in a way that makes labels hard to read.
- Labels should be placed outside the wire path and away from the resistor body.
- Resistor endpoints should align to named nodes and wire routing, not to absolute coordinates.

### Battery style

- Battery symbols should show both long and short plates clearly.
- The positive terminal should be explicit and controllable via API.
- Labels for emf or voltage should be placed outside the component and not on top of the battery plates.
- The symbol should support horizontal and vertical orientations consistently.

### Node style

- Nodes should be visible dots or junctions to indicate potential points.
- Node labels should be placed outside the local wire cluster, with anchors chosen to minimize collisions.
- Named nodes should be the primary way to connect components.

### Current-arrow style

- Current arrows should be drawn outside the main wire path when possible.
- They should be smooth and preferably curved around corners rather than forcing straight overlaps.
- Current labels should be offset from the arrow, placed outside the wire region.
- Arrowheads should be distinct and consistently sized across the diagram.

### Potential-label style

- Potential labels should use a separate semantic style from component labels.
- They should be placed next to visible nodes, not on top of wires.
- Labels should use consistent anchors and offset values.
- Potential text should be legible in both print and color modes.

### Component-label style

- Component labels should remain outside wires and not overlap the component symbol.
- Labels may use `above`, `below`, `left`, or `right` with a configurable distance.
- For compact circuits, labels can be moved toward the tip of the component icon rather than centered on the wire.
- Voltage or polarity annotations should be clearly separated from current and node labels.

## Proposed v2 API

The `cp-circuits-v2` API should be centered on named nodes and connections:

- `\cpCircuitNode` — create a named potential node with visible junction dot and optional label.
- `\cpWireBetween` — draw a wire between two named nodes.
- `\cpResistorBetween` — place a resistor between two named nodes with external label placement.
- `\cpBatteryBetween` — place a battery between two named nodes with explicit `plus side` and orientation control.
- `\cpCurrentAlong` — draw a current arrow along a routed wire or wire segment, with offset and curved placement.
- `\cpPotentialLabel` — place a potential annotation at a named node.
- `\cpGalvanometerBetween` — place a galvanometer between two nodes for bridge circuits.

Later support should include:

- `\cpCapacitorBetween`
- `\cpDiodeBetween`
- `\cpSwitchBetween`
- `\cpACSourceBetween`
- `\cpAmmeterBetween`
- `\cpVoltmeterBetween`

## API design notes

- All `Between` commands should accept named node endpoints rather than raw coordinates.
- Wires and components should be able to use optional named path segments for routing.
- Current arrows should be able to follow a named segment or a small offset curve around corners.
- Node creation should separate the visual junction marker from the logical node name.
- Semantic styles should allow `worksheet` and `color` modes.

## Pseudocode examples

### Simple loop circuit

```tex
\begin{cpCircuitDiagram}[mode=worksheet]
  \cpCircuitNode{name=a, at={(0,0)}, label={$a$}}
  \cpCircuitNode{name=b, at={(0,3)}, label={$b$}}
  \cpCircuitNode{name=c, at={(4,3)}, label={$c$}}
  \cpCircuitNode{name=d, at={(4,0)}, label={$d$}}

  \cpResistorBetween{a}{b}[label={$R_1$}]
  \cpBatteryBetween{b}{c}[label={$\mathcal{E}$}, plus side=c]
  \cpResistorBetween{c}{d}[label={$R_2$}]
  \cpWireBetween{d}{a}

  \cpCurrentAlong{a}{b}{label={$I$}}
\end{cpCircuitDiagram}
```

### Wheatstone bridge / galvanometer bridge

```tex
\begin{cpCircuitDiagram}[mode=color]
  \cpCircuitNode{name=A, at={(0,0)}, label={A}}
  \cpCircuitNode{name=B, at={(4,0)}, label={B}}
  \cpCircuitNode{name=C, at={(0,3)}, label={C}}
  \cpCircuitNode{name=D, at={(4,3)}, label={D}}
  \cpCircuitNode{name=G, at={(2,1.5)}, label={G}}

  \cpResistorBetween{A}{C}[label={$R_1$}]
  \cpResistorBetween{C}{D}[label={$R_2$}]
  \cpResistorBetween{A}{B}[label={$R_3$}]
  \cpResistorBetween{B}{D}[label={$R_4$}]
  \cpGalvanometerBetween{C}{D}[label={$G$}]
  \cpBatteryBetween{B}{A}[label={$\mathcal{E}$}, plus side=A]

  \cpCurrentAlong{A}{C}[label={$I_1$}]
  \cpCurrentAlong{A}{B}[label={$I_3$}]
\end{cpCircuitDiagram}
```

### Rectangular network with multiple batteries and resistors

```tex
\begin{cpCircuitDiagram}[mode=worksheet]
  \cpCircuitNode{name=a, at={(0,0)}, label={$a$}}
  \cpCircuitNode{name=b, at={(0,2.5)}, label={$b$}}
  \cpCircuitNode{name=c, at={(5,2.5)}, label={$c$}}
  \cpCircuitNode{name=d, at={(5,0)}, label={$d$}}
  \cpCircuitNode{name=e, at={(2.5,0)}, label={$e$}}

  \cpResistorBetween{a}{b}[label={$R_2$}]
  \cpResistorBetween{b}{e}[label={$R_1$}]
  \cpResistorBetween{e}{d}[label={$R_3$}]
  \cpBatteryBetween{b}{c}[label={$
      \mathcal{E}_1$}, plus side=c]
  \cpResistorBetween{c}{d}[label={$R_4$}]
  \cpBatteryBetween{a}{e}[label={$
      \mathcal{E}_2$}, plus side=e]

  \cpCurrentAlong{b}{c}[label={$I_1$}]
  \cpCurrentAlong{a}{e}[label={$I_2$}]
\end{cpCircuitDiagram}
```

## Staged implementation plan

### Stage A: style tokens and named nodes

- Define circuit style tokens for wires, nodes, resistors, batteries, labels, and current arrows.
- Introduce `\cpCircuitNode` with named node creation.
- Ensure node labels can be placed outside the node marker.

### Stage B: wire and resistor between nodes

- Implement `\cpWireBetween` to connect named nodes.
- Implement `\cpResistorBetween` with clear label placement.
- Keep the old `\cpResistor` primitive for compatibility.

### Stage C: battery between nodes with plus side

- Implement `\cpBatteryBetween` with explicit `plus side`.
- Support horizontal and vertical battery geometry.
- Add polarity annotation outside the battery symbol.

### Stage D: current arrows along straight segments

- Implement `\cpCurrentAlong` for straight wire segments.
- Place current labels outside the wire path with configurable offset.
- Keep current arrow styles separate from component labels.

### Stage E: curved current arrows around corners

- Add path-aware current arrows and offsets.
- Allow `\cpCurrentAlong` to follow an existing routed connection or a small curved detour.
- Ensure arrowheads remain outside the main wire bundle.

### Stage F: bridge circuit demo

- Add a dedicated `\cpGalvanometerBetween` primitive.
- Build a bridge or Wheatstone example using the v2 API.
- Validate label placement and current-arrow spacing.

### Stage G: replace old gallery circuit examples only after v2 is stable

- Keep legacy `cp-circuits.tex` in place during development.
- Do not update `gallery-all.tex` until v2 is stable.
- Once stable, replace only the old gallery circuit examples with v2 calls.

## Notes

- `cp-circuits-v2` should be additive: allow legacy circuits to continue working while new semantic primitives are introduced.
- The goal is not a complete rewrite in one pass, but a layered improvement path from named nodes to full path-aware current arrows.
- Visual consistency, explicit polarity, and uncluttered label placement are the highest priorities.
