# Circuits V2 Notes

## Loading

For current v2 demos, load the circuit v2 file directly instead of loading the full legacy package:

```tex
\makeatletter
\def\input@path{{../../lib/}}
\makeatother
\usepackage{tikz}
\input{tikz/cp-circuits-v2.tex}
```

Use the explicit v2 names while this API is being developed:

```tex
\begin{cpCircuitVTwoDiagram}
  \cpCircuitVTwoNode[name=A, at={(0,0)}, label={$a$}, label anchor=left]
  \cpCircuitVTwoNode[name=B, at={(2,0)}, label={$b$}, label anchor=right]
  \cpResistorVTwoBetween[from=A, to=B, label={$R_1$}, label side=above]
\end{cpCircuitVTwoDiagram}
```

## Recommended Development Commands

From `diagrams/demos/circuits`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error demo-circuits-v2-basic.tex
pdflatex -interaction=nonstopmode -halt-on-error demo-circuits-v2-battery.tex
pdflatex -interaction=nonstopmode -halt-on-error demo-circuits-v2-current.tex
pdflatex -interaction=nonstopmode -halt-on-error demo-circuits-v2-corner-current.tex
```

From `diagrams/demos/gallery`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error gallery-all.tex
```

Compile the v2 demo after v2 changes, and compile `gallery-all.tex` to confirm the legacy package still works.

## Legacy Alias Warning

`canonical-physics.sty` currently loads `tikz/cp-circuits.tex`, which defines legacy names such as `\cpCircuitNode`. `cp-circuits-v2.tex` keeps guarded aliases for compatibility, but does not redefine an alias if it already exists.

For development demos, prefer:

- `\cpCircuitVTwoNode`
- `\cpWireVTwoBetween`
- `\cpResistorVTwoBetween`
- `\cpBatteryVTwoBetween`
- `\cpCurrentVTwoAlong`
- `\cpCurrentVTwoAroundCorner`
- `cpCircuitVTwoDiagram`

This avoids ambiguity when legacy circuit macros are loaded elsewhere.

## Implemented Features

- A basic `cpCircuitVTwoDiagram` TikZ environment.
- Style tokens for v2 wires, nodes, resistors, component labels, and node labels.
- Named circuit nodes that create TikZ coordinates.
- Straight wires between named nodes.
- Zigzag resistors between named nodes, including horizontal, vertical, and diagonal connections.
- Batteries between named nodes, including horizontal, vertical, and diagonal connections.
- Resistor labels with `label side=auto`, `above`, `below`, `left`, `right`, `cw`, and `ccw`.
- Battery labels with the same `label side` options, configurable polarity, plate sizes, and plate gap.
- Straight current arrows along named-node segments, with independent arrow offset and label placement.
- Curved current arrows around one right-angle corner, with inside/outside and manual cw/ccw placement.
- `label pos` and `label distance` for resistor label placement.

## Not Yet Implemented

- Galvanometers.
- Capacitors.
- Diodes.
- Switches.
- Higher-level circuit network macros.
