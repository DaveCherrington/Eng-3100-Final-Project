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

## What's in this repository

| File | What it is |
| --- | --- |
| `index.html` | The app: both modules in one file. Open it in any browser. |
| `README.md` | This file. |
| `CE 3100 Final Project Checklist.docx` | Snapshot of the group checklist. |
| `CE 3100 Validation Report (Draft).docx` | Snapshot of the validation report draft. |

The checklist and validation report are live, editable docs shared with the
group; the .docx files are copies and can go out of date.
