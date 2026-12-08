# Transportation Design Calculator

A small, self-contained browser app with two transportation-engineering modules:

1. **Horizontal curve check** — estimates the required side-friction factor for an entered speed/radius/superelevation, and the minimum radius using the allowable friction factor entered by the user.
2. **Stopping sight distance (SSD)** — estimates perception-reaction and braking distances, then reports their total.

## Use it

Open `index.html` in any modern web browser. Pick a module, enter the values (the example values are prefilled), and select its calculate button. The result includes a brief interpretation and the equation used. No installation, account, or internet connection is needed.

## Equations and units

The calculator uses U.S. customary units and these common simplified forms:

- Horizontal curve: `e + f = V² / (15R)` and `Rmin = V² / [15(e + fallow)]`, with speed `V` in mph, radius `R` in feet, and superelevation `e` as a decimal.
- Stopping sight distance: `SSD = 1.47Vt + V² / [30(f + G)]`, with speed `V` in mph, reaction time `t` in seconds, friction factor `f` dimensionless, and grade `G` as a decimal (upgrade positive, downgrade negative).

The values for friction, reaction time, superelevation, and design criteria vary by course and agency. Use the factors and standards specified for your assignment; results are for learning and preliminary checks, not final engineering design.
