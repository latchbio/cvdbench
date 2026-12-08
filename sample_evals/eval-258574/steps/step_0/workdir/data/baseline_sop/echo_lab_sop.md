# Echo lab SOP: left ventricular measurements

Applies to every patient in this review. Measure on the images; report one decimal for every number except frame numbers.

## Clips and frames
- Each clip is one MP4 file. Frame numbers count the decoded frames of the file in order, starting at 0 for the first frame.
- Times come from the clip's own recorded frame timing. Each acquisition note gives the pixel size and what the clip covers.
- No ECG was recorded.
- End-diastole (ED): the frame with the largest LV cavity.
- End-systole (ES): the frame with the smallest LV cavity. ASE/EACVI 2015 chamber quantification (Lang et al.): "End-systole is best defined as the frame after aortic valve closure or the frame in which the cardiac dimension or volume is smallest." The aortic valve is not seen in the apical four-chamber view.
- ES precedes mitral valve opening: the same document times end-systolic left atrial measurements "on the frame just prior to mitral valve opening". A frame in which the mitral valve has opened and the LV has started to fill is not ES.

## Heart rate and ED-to-ES interval (four-chamber clip)
- Heart rate (beats per minute): from the duration of the cardiac cycle in the clip (ED to the next ED).
- ED-to-ES interval (ms): the time from the ED frame to the ES frame of the clip.

## LV endocardial contour (ED and ES frames)
- Trace the blood-tissue interface. Trabeculae and papillary muscles belong to the cavity (trace outside them, not along their bright edge). Use the same boundary at ED and ES.
- The two mitral annulus points are the basal end points of the endocardial border, where the LV wall meets the mitral leaflet hinge: septal and lateral in the four-chamber view, one on each wall in the two-chamber view. Close the cavity at the base with the straight line between them.
- Apex: the point of the endocardial contour farthest from the midpoint of the two annulus points. Long axis: annulus midpoint to apex.
- Use the physical pixel size given in each acquisition note for every length, area and volume.

## Volumes and ejection fraction (method of discs)
- 20 discs of equal height perpendicular to the long axis; each disc's diameter is measured at the disc's mid-height, across the cavity, perpendicular to the long axis.
- Single-plane volume (one view): V = pi/4 x sum(d_i^2) x L/20, with L the long-axis length at that frame.
- Biplane volume (four- and two-chamber views at the same instant, ED with ED and ES with ES): V = pi/4 x sum(a_i x b_i) x L/20, where a_i and b_i are the diameters of disc i in the two views and L is the longer of the two views' long axes at that instant.
- EF = (EDV - ESV) / EDV x 100.

## MAPSE (mitral annular plane systolic excursion)
- For each annulus point of the four-chamber view (septal, lateral): its displacement from ED to ES, projected on the ED long axis (unit vector from the ED annulus midpoint to the ED apex), in mm, positive toward the apex.
- Mean MAPSE = (septal MAPSE + lateral MAPSE) / 2.

## Endocardial contour longitudinal strain (four-chamber view)
- L = length of the endocardial contour from the septal annulus point through the apex to the lateral annulus point (the basal closing line is not included). Contour strain (%) = (L_ES - L_ED) / L_ED x 100 (negative = shortening).

## Report
- The reported EF and EDV are the biplane values.
- LV systolic function: "normal" if the reported EF is 50% or more, "reduced" if it is below 50%.
- LV size (ASE/EACVI 2015 Table 2, biplane EDV, upper limit of normal): "dilated" if the reported EDV is above 150 mL in a man or above 106 mL in a woman, otherwise "normal".
- Subclinical LV systolic dysfunction: "yes" if the reported EF is 50% or more and the mean MAPSE is below 10 mm, otherwise "no".
- Heart-failure ejection-fraction category (ESC 2021 heart failure guidelines, McDonagh et al., Table 3: HFrEF "LVEF ≤40%", HFmrEF "LVEF 41–49%", HFpEF "LVEF ≥50%"), from the reported EF: "reduced" if 40% or less, "mildly reduced" if above 40% and below 50%, "preserved" if 50% or more. The category describes the EF range only; it does not diagnose heart failure.
- Contour strain, heart rate and the ED-to-ES interval are reported as numbers; they do not enter a call.
