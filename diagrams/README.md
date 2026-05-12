# Canonical Physics Diagrams

This folder contains the first reusable TikZ/PGFPlots diagram subsystem for `canonical-library`.

It is intentionally small in V1. The goal is to make future manual question authoring easier by keeping:

- reusable library source in `diagrams/lib`
- reusable instance manifests in `diagrams/manifests`
- compiled outputs in `diagrams/output`
- optional compatibility copies for the current asset pipeline under `assets/images/manual/diagrams`

## V1 coverage

Implemented public macros:

- Core: `\cpSetup`, `\cpLabel`
- Mechanics primitives: `\cpBlock`, `\cpMass`, `\cpPulley`, `\cpStringSegment`, `\cpSpring`, `\cpIncline`, `\cpForceArrow`, `\cpGroundLine`, `\cpPointMass`
- Mechanics systems: `\cpBlockOnFloor`, `\cpBlockOnSlope`, `\cpTwoMassPulleySystem`, `\cpFreeBodyDiagramBlock`
- Axes and graphs: `\cpAxes`, `\cpBlankGraphAxes`, `\cpVelocityTimeGraph`, `\cpDisplacementTimeGraph`, `\cpSHMDisplacementTime`, `\cpSHMPhaseComparison`
- Field markers: `\cpFieldDotRegion`, `\cpFieldCrossRegion`, `\cpFieldMarkerRegion`
- Circuits: `\cpCircuitDiagram`, `\cpCircuitWire`, `\cpCircuitNode`, `\cpCircuitJunction`, `\cpResistor`, `\cpCircuitResistor`, `\cpBattery`, `\cpCircuitBattery`, `\cpCurrentArrow`, `\cpCircuitCurrent`, `\cpCircuitSimpleLoop`, `\cpCircuitRectangularNetwork`

## Usage pattern

For diagrams, load the package from inside this folder structure:

```tex
\makeatletter
\def\input@path{{../../lib/}}
\makeatother
\usepackage{canonical-physics}
```

Example:

```tex
\cpBlockOnSlope[
  angle=30,
  block label={$m$},
  show weight=true,
  show normal=true
]
```

Example graph:

```tex
\cpVelocityTimeGraph[
  xmin=0, xmax=20,
  ymin=0, ymax=30,
  points={(0,30) (20,0)},
  grid=major
]
```

## Demos

Start with these demo files:

- `demos/mechanics/demo-primitives-mechanics.tex`
- `demos/mechanics/demo-systems-mechanics.tex`
- `demos/graphs/demo-motion-graphs.tex`
- `demos/graphs/demo-shm-graphs.tex`
- `demos/fields/demo-dot-cross-regions.tex`
- `demos/gallery/gallery-all.tex`
- `demos/circuits/demo-rectangular-network.tex`

Circuit authoring usually starts with `\cpCircuitDiagram` plus the component primitives, then moves up to ready-made helpers such as `\cpCircuitSimpleLoop` and `\cpCircuitRectangularNetwork`.

## Manifest compilation

Minimal manifest compilation is handled by:

- `scripts/compile_manifest.py`

Example:

```bash
python diagrams/scripts/compile_manifest.py --manifest diagrams/manifests/mechanics/block-on-slope-basic.json
```

Behavior:

- writes generated TeX into `diagrams/output/_build`
- compiles to PDF if `pdflatex`, `lualatex`, or `tectonic` is available
- copies final PDFs into `diagrams/output/pdf/manifests/...`
- can optionally copy compiled PDFs into `assets/images/manual/diagrams/...`

V1 assumption:

- PDF compilation depends on an external TeX engine being installed
- PNG and SVG export are intentionally not automated yet

## Source of truth

The intended long-term source of truth is:

- template code in `diagrams/lib`
- instance metadata in `diagrams/manifests` or future question JSON
- compiled asset paths stored for the current rendering workflow

That keeps authoring reusable while staying compatible with the existing asset-based question pipeline.
