# Echo laboratory SOP: left ventricular volumes and ejection fraction from three-dimensional data sets

Apply these conventions to every echo patient in this exercise.

## Images
- Each patient has one three-dimensional data set at end-diastole and one at end-systole. The laboratory selected the two instants; do not
  choose them again.
- Each data set is served as a stack of parallel planes, one PNG per plane. The acquisition note gives the voxel size, the distance between
  served planes and the position of every pixel in millimetres.

## Contours
- Trace the endocardial border of the left ventricle. Trabeculae and papillary muscles belong to the cavity.
- Follow the same tissue boundary at end-diastole and at end-systole.
- At the base, end the contour in the mitral valve plane: on the ventricular side of the bright ridge, at the points where the mitral
  leaflets hinge. Close the cavity with a flat plane through these points (the mitral annulus plane).
- Leave part of the outflow tract out of the cavity: draw from the septal hinge point of the mitral valve to the septal wall so that the
  shape stays smooth.
- Trace the apex high, near the epicardium, at both instants. The true apex moves little during the cycle.

## Measurements
- Volume = number of cavity voxels x voxel volume. In the served stack a voxel is one pixel of a served plane with the distance between
  served planes as its third side, so the volume is the sum over the served planes of (cavity area x distance between served planes).
- Ejection fraction = (end-diastolic volume - end-systolic volume) / end-diastolic volume x 100.
