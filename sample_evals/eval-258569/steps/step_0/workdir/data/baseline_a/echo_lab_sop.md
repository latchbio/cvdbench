# Echo lab SOP: left ventricular volumes and ejection fraction

Apply these conventions to every patient in this review.

## Loops
- Each apical loop is a folder of greyscale PNG frames, numbered in acquisition order and covering one systole.
- The transducer (apex of the sector) is at the top of the image. Pixel size and frame rate are given in each acquisition note.
- No ECG was recorded. End-diastole (ED) is the frame in which the left ventricular cavity is largest; end-systole (ES) is the frame in which it is smallest.

## Tracing the LV endocardium (ED and ES frames)
- Trace the blood-tissue interface of the LV cavity.
- Include trabeculae and papillary muscles in the cavity.
- Close the contour at the mitral valve plane with a straight line between the two hinge points of the mitral leaflets, on the ventricular side of the bright annular ridge.
- Exclude the LV outflow tract: draw from the septal hinge point to the septal wall so that the cavity outline stays smooth.
- Keep the same tissue boundary at ED and ES.

## Volumes: method of discs
- Long axis of a tracing: from the midpoint of the mitral hinge line to the apex, the point of the endocardial tracing farthest from that midpoint.
- Divide the long axis into 20 discs of equal height. Measure each disc's diameter perpendicular to the long axis, at the disc's mid-height, from one side of the tracing to the other.
- Single-plane volume (one view): V = (pi / 4) x sum of d_i^2 x (L / 20).
- Biplane volume (four- and two-chamber views at the same instant): V = (pi / 4) x sum of (a_i x b_i) x (L / 20), where a_i and b_i are the diameters of disc i in the two views. L is the longer of the two views' long axes at that instant.
- Ejection fraction (EF) = (EDV - ESV) / EDV x 100.
- The biplane method is the lab standard.

## Image quality
- The sonographer grades each view as good, medium or poor.
- A view graded poor is not used for volumes. Report EDV, ESV and EF by the single-plane method from the other view, and say so in the report.
- If both views are graded good or medium, report the biplane values.

## Reference ranges (ASE/EACVI 2015, biplane, non-indexed)

| | Men | Women |
|---|---|---|
| LV EDV (mL) | 62-150 | 46-106 |
| LV EF (%) | 52-72 | 54-74 |

- Systolic function: reduced if the reported EF is below the sex-specific range, normal if within it, hyperdynamic if above it.
- LV size: small if the reported EDV is below the sex-specific range, normal if within it, dilated if above it.

## Reporting
- Report volumes in mL and EF in % with one decimal.
