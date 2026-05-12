# Mechanics Force Label Rules

This document defines visual rules for force-vector labels in the TikZ physics diagram library.
It is based on current `\cpForceArrow` options:
- `label side = auto / left / right / above / below / cw / ccw`
- `label pos`
- `label distance`

## General Principles

- Labels should not overlap the object being acted on.
- Labels should not sit between an object and a contact surface unless there is no better option.
- Labels should usually be near the middle of the arrow or slightly toward the arrow tip.
- Labels should not collide with another arrow, wire, surface, pulley, or object.
- Labels should not obscure the physical meaning of the vector.

## Rules by Force Role

### Weight `W` or `mg`
- Common direction: downward.
- Preferred label side: `right` or `left`, depending on whether the arrow is drawn along the object surface.
- Use `label pos` near `0.6` or `0.7` to move the label slightly toward the tip.
- Avoid placing the label between the object and the ground or support surface.

### Normal reaction `N`
- Common direction: upward, perpendicular to the contact surface.
- Preferred label side: `left` or `right` for vertical normals, `above` or `below` for sloped normals, or `ccw` for rotated systems.
- Keep the label outside the contact region, not inside the gap between object and surface.

### Friction `f`
- Common direction: horizontal or along the surface.
- Preferred label side: `above` or `below` when the arrow is near the contact surface.
- If the force runs along a surface, place the label away from the surface and away from the object.

### Tension `T`
- Common direction: along a string, rope, or cable.
- Preferred label side: `above` for horizontal or descending strings, `below` for ascending strings, or `cw` / `ccw` to follow rope direction.
- Keep the label outside the pulley path and away from other nearby force arrows.

### Applied force `F`
- Common direction: depends on the problem, often horizontal or at an incline.
- Preferred label side: `above`, `below`, `left`, or `right` based on available clear space.
- Use `label pos` near `0.5` or `0.6` for general forces, and `label distance` to avoid object overlap.

### Drag
- Common direction: opposite motion, usually horizontal or along the flow.
- Preferred label side: `above` or `below`, positioned away from the object.
- Keep the label on the outside of the vector path, not in the gap near the object.

### Buoyancy
- Common direction: upward.
- Preferred label side: `left` or `right` if the arrow is vertical.
- Place the label outside the fluid body and away from any surface annotation.

### Acceleration / velocity arrows
- Common direction: direction of motion or reference axis.
- Preferred label side: `above` or `below` for horizontal arrows, `left` or `right` for vertical arrows.
- Use `label side = cw` / `ccw` for rotated coordinate axes if the arrow label should remain on one consistent side.

## Separate Rules for Diagram Types

### Free-body diagrams
- Force labels should be placed outside the body, ideally on the side of the arrow away from the body.
- Use `label side = above` or `right` for a vertical force on the right side of a point mass.
- Avoid placing labels in the empty space between the body and the contact surface.

### Object-in-scene diagrams
- Force labels should avoid colliding with the scene geometry.
- Place labels outside the object and away from surfaces that define the scene.
- Choose `label side` with the largest open area next to the arrow.

### Inclined planes
- For weight, prefer `label side = right` or `left` so the label sits away from the plane.
- For normal force, `label side = ccw` / `cw` can keep the label on the free side of the arrow.
- For friction, `label side = above` is typically best when the force is drawn along the slope.

### Pulley systems
- Tension labels should be outside the pulley loop and away from nearby arrows.
- Avoid labels that sit between the rope and the pulley.
- Use `label side = above` for horizontal tension arrows and `label side = right` / `left` for vertical segments.

### Floating / sinking objects
- Buoyancy labels should stay outside the fluid body.
- Weight labels should stay outside the object and not hide the body shape.
- If the object is partially submerged, choose `label side` so labels are in open space.

### Objects with multiple horizontal forces
- Use `label side = above` or `below` consistently for each arrow to avoid crossing labels.
- Spread labels by varying `label pos` when several arrows share the same object.
- Do not place one label directly above another arrow’s tip or origin.

## Force Role Table

| Force role | Common direction | Preferred label side | Notes | Example options |
|---|---|---|---|---|
| Weight `W` / `mg` | Down | `right` / `left` | Keep label away from support surface | `label side=right, label pos=0.65` |
| Normal `N` | Up | `left` / `right` / `ccw` | Place outside contact surface | `label side=left` |
| Friction `f` | Along surface | `above` / `below` | Place away from surface line | `label side=above` |
| Tension `T` | Along rope | `above` / `cw` / `ccw` | Keep outside pulley path | `label side=above` |
| Applied `F` | Varies | `above` / `below` / `left` / `right` | Choose based on scene clearance | `label side=above, label pos=0.6` |
| Drag | Opposite motion | `above` / `below` | Avoid body overlap | `label side=above, label distance=12pt` |
| Buoyancy | Up | `left` / `right` | Place outside fluid body | `label side=left` |
| Accel / velocity | Along motion | `above` / `below` / `cw` / `ccw` | Keep labels on clear side of axes | `label side=cw, label pos=0.55` |

## Example `\cpForceArrow` Calls

```tex
\cpForceArrow[from={(2.0,1.6)}, direction=-90, length=1.5, label={$W$}, label side=right, label pos=0.65]
\cpForceArrow[from={(2.0,2.2)}, direction=90, length=1.4, label={$N$}, label side=left]
\cpForceArrow[from={(1.1,1.6)}, direction=180, length=1.2, label={$f$}, label side=above]
\cpForceArrow[from={(2.9,1.6)}, direction=0, length=1.2, label={$T$}, label side=above]
\cpForceArrow[from={(1.3,0.5)}, direction=0, length=1.2, label={$F$}, label side=above, label pos=0.7]
\cpForceArrow[from={(1,3)}, direction=90, length=1.5, label={$B$}, label side=left]
\cpForceArrow[from={(1,3)}, direction=-90, length=1.5, label={$W$}, label side=right, label pos=0.65]
\cpForceArrow[from={(9,0)}, direction=45, length=2, label={$F_9$}, label side=cw]
```

## Manual override expected

Automatic placement cannot solve every diagram.
`label side` must remain explicitly controllable so authors can override placement when the automatic or default spacing would collide with other arrows, nearby objects, surfaces, or labels.

- Use `label side` when the default label position would sit between an object and a contact surface.
- Use `label pos` to move a label slightly toward the arrow tip or base.
- Use `label distance` to move the label farther from the arrow and avoid nearby geometry.

Explicit control is essential for clear, professional diagrams in complex mechanics scenes.