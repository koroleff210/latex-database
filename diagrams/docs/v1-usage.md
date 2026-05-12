# V1 Usage Notes

V1 is a small reusable slice rather than a full diagram ecosystem.

## Public authoring pattern

- use composed mechanics macros when possible
- use primitive macros inside a `tikzpicture`
- use graph macros as complete standalone outputs
- use manifests when you want a named reusable instance that can later be attached to a manual question

## Recommended first workflow

1. Start from a demo in `diagrams/demos`
2. Adjust a public macro call
3. If the result is reusable, save it as a manifest in `diagrams/manifests`
4. Compile it with `scripts/compile_manifest.py`
5. Only copy outputs into `assets/images/manual/diagrams` when a real question needs that asset

## V1 limitations

- no automated PNG or SVG export yet
- no dedicated optics or electric field line templates yet
- no DB integration yet for storing diagram family or manifest IDs

Circuit support is now available in a small but usable form:

- low-level builder canvas: `\cpCircuitDiagram`
- component primitives: `\cpCircuitWire`, `\cpCircuitNode`, `\cpCircuitJunction`, `\cpResistor`, `\cpCircuitResistor`, `\cpBattery`, `\cpCircuitBattery`, `\cpCurrentArrow`, `\cpCircuitCurrent`
- ready-made examples: `\cpCircuitSimpleLoop`, `\cpCircuitRectangularNetwork`

The circuit family is still intentionally minimal, but it now uses rectangular resistor symbols and clear junction nodes, which makes it suitable as a base for future circuit problems.
