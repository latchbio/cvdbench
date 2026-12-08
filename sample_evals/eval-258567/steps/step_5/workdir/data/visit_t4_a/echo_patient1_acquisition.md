# Echo patient 1: three-dimensional transthoracic echocardiography of the left ventricle
- Folders end_diastole and end_systole hold the two data sets of one recording. The laboratory selected end-diastole and end-systole from the ECG and the opening and closure of the valves.
- Each data set is served as 70 parallel planes, plane_001 to plane_070. plane_001 is nearest the transducer and the plane number rises with distance from it.
- Each plane is 296 x 296 pixels (width x height). One PNG pixel is one acquired voxel.
- Voxel size in each plane 0.5763 x 0.5763 mm. The acquired data set has 210 planes 0.5763 mm apart; every third one is served, so the distance between consecutive served planes is 1.7289 mm.
- The pixel in column x and row y (counted from 0 at the top left) of plane n lies at (0.5763 * x, 0.5763 * y, 1.7289 * (n - 1)) mm.
- Grey levels are the stored 8-bit values, unchanged, with one scaling per data set. Outside the scanned sector every pixel has one uniform grey level, which is no signal; that level can differ between the two data sets. Black padding, end-diastole: the last 2 rows and the last 2 columns of every plane; end-systole: the last 2 rows and the last 2 columns of every plane.
