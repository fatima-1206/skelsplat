# Phase 6: recovered evidence (29 November 2026)

Recovered from the executed notebook, not from the missing recovery archive. No new experiments were run. The notebook logs report the optimizer audit passed and 650 GPU runs succeeded, zero failed. The run stopped at its configured 650 new-run cap. The final reporting cell did not execute. Values below are averages of logged MPJPE rounded to 0.001 mm.

| Condition | Prepared pairs | Completed pairs | Baseline final (mm) | Gated final (mm) | Reduction (%) | Improved / worsened / tied |
|---|---:|---:|---:|---:|---:|---:|
| clean | 600 | 78 | 27.763 | 26.850 | 3.29 | 46 / 30 / 2 |
| view_outlier_80px | 64 | 64 | 43.057 | 32.977 | 23.41 | 44 / 20 / 0 |
| gaussian_6px | 64 | 64 | 42.596 | 39.206 | 7.96 | 35 / 29 / 0 |
| image_occlusion | 57 | 57 | 31.893 | 31.580 | 0.98 | 26 / 26 / 5 |
| image_lowres4x | 62 | 62 | 30.174 | 29.317 | 2.84 | 37 / 22 / 3 |

## Interpretation
- New evaluation excludes the prior 200 development selections; it still uses only MPI S1/Seq1. 720 attempted, 600 accepted, 78 clean pairs optimized; the 642 target was not reached. The 78 clean pairs are the available scheduled subset, not a representative full-600 evaluation.
- All four stress conditions completed their valid paired subsets. Occlusion and low-resolution conditions had 7 and 2 unavailable pairs respectively out of 64. Do not hide these detection/initialization exclusions.
- Camera outlier reduction is 23.41% in this corrected, held-out same-sequence experiment; old 50.78% was exploratory and uses a different pipeline. Outliers are synthetic per-joint camera perturbations, not proof of real-world whole-camera failure. Improvements are average differences; some individual cases worsen.
- Both methods share MPI anatomical loss and calibration adaptation. No controlled Panoptic-to-MPI degradation claim. No claim of statistically significant differences without uncertainty analysis.
- Scene IDs are local to each condition. Do not match across conditions by scene ID or infer source-frame IDs. Rounded stdout cannot reconstruct 3D coordinates, gradients, full precision metrics, matched clean-to-stress analysis, or temporal-block CIs.

## Next actions
1. Check Kaggle saved notebook versions / Output tab for the actual `MPI_Phase6_Recovery.tar.gz`. If found, preserve it and execute the original report cell with matching state.
2. If unrecoverable, keep this evidence bundle and report Phase 6 as partial. It is not a resumable checkpoint. Do not rerun 650 GPU experiments just to recover scalar metrics.
3. For qualitative and live demonstration, use the existing verified Panoptic recovery where available and generate fresh, clearly labeled MPI examples in a small targeted run. Do not fabricate skeletons from logged scalar errors or report new demo results as original experiment predictions.
4. Prioritize demo, report, and slides; full clean expansion is optional for the course.
