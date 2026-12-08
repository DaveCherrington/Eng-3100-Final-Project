# Horizontal Curve Module

This repository's initial module provides calculations for simple circular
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
