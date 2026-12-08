# CE 3100 Design Toolkit (List A)

## The app: `index.html`

Open `index.html` in any browser. Nothing to install. It holds both modules:

1. **Horizontal curves**: minimum radius from design speed, superelevation and
   side friction; degree of curve; tangent, curve length, middle ordinate and
   external distance; PC and PT stations; stopping sight distance and the
   sight-clearance check (plus the longest SSD a given clearance allows).
2. **Vertical curves**: crest (H₁, H₂) and sag (headlight H, β) minimum length
   for SSD with the S < L / S > L check; K-value; PVC, PVI and PVT stations and
   elevations; elevation at any station; high or low point.

Each module has a **"What do you need to find?"** menu:

- Horizontal: design a curve; curve elements from any two known values
  (R, D, Δ, T, L, M, E, LC) plus PI/PC/PT from any one station; solve
  R = V²/[g(f + e)] for V, R, e or f; sight clearance (find M, the longest
  SSD and safe speed, or the smallest radius); SSD solved for any variable.
- Vertical: design a curve (minimum length, length from K, elevation at a
  station, station at an elevation); length through a given point; length
  that puts the high/low point at a station; design speed an existing curve
  allows; SSD solved for any variable.

Every result shows a numbered step table (equation, substitution, source) and
plain-language input checks. Equation sources are listed in the `SRC` object
near the top of the script, so add equation numbers from your edition of
Mannering & Washburn there.

The app works in ft/s with g = 32.2 ft/s² (for example R = V²/[g(f + e)]), so
minimum radius differs from the rounded V²/[15(e + f)] form by about 0.2%.

## Python module: `horizontal_curves.py`

This module provides calculations for simple circular
horizontal curves in `horizontal_curves.py`.

## Included calculations

- Minimum radius from design speed, superelevation, and a supplied side-friction
  factor. The side-friction factor is explicit because its permitted value
  depends on the design standard and context.
- Tangent length, curve length, middle ordinate, external distance, and PC/PT
  stations from radius, intersection/deflection angle, and PI station.
- Horizontal sightline clearance requirement and a pass/fail check against
  available inside clearance.

## Units and conventions

Use `units="us"` for speed in mph and distances in feet, or
`units="metric"` for speed in km/h and distances in metres. Superelevation and
side friction are decimals (for example, `0.08` for 8%). Curve angles are in
degrees. Stations are numeric distances along the alignment in the selected
distance unit; for example, `12500` means station 125+00 when using feet.

The minimum-radius equations are `R = V² / (15(e + f))` (US customary) and
`R = V² / (127(e + f))` (metric). This module does not select design values or
replace checks against the governing roadway design standard. For sight
distance, provide the design sight distance and actual available clearance;
the module returns the required middle ordinate and whether the clearance is
adequate.

## Example

```python
from horizontal_curves import (
    check_sight_distance,
    horizontal_curve,
    minimum_radius,
)

radius = minimum_radius(60, superelevation=0.08, side_friction=0.12)
curve = horizontal_curve(radius, delta_degrees=35, pi_station=12500)
check = check_sight_distance(
    curve.radius,
    curve.length,
    sight_distance=570,
    available_clearance=18,
)

print(curve.pc_station, curve.pt_station, check.passes)
```

Run the tests with:

```bash
python -m unittest discover -s tests
```
