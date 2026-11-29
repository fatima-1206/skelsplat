# Data sources, citations and publishing precautions

- SkelSplat: https://github.com/laurabragagnolo/SkelSplat (paper: *SkelSplat: Robust Multi-view 3D Human Pose Estimation with Differentiable Gaussian Rendering*, WACV 2026).
- MeTRAbs: https://github.com/isarandi/metrabs (model URL in executed notebooks: https://bit.ly/metrabs_l).
- CMU Panoptic: http://domedb.perception.cs.cmu.edu/ (sequences `171204_pose5` and `171204_pose6`).
- MPI-INF-3DHP: https://vcai.mpi-inf.mpg.de/3dhp-dataset/ (S1/Seq1, selected frames).
- Literature shortlist: OnlineHMR and GAtFuN. Consult their original paper metadata before preparing the final bibliography. Only SkelSplat was implemented as the core baseline.

## Do not publish the local-only folder

The supplied `mpi_inf_3dhp.zip` contains `mpi_inf_3dhp/license.txt`, which permits non-commercial use but expressly restricts publication and redistribution of the software/data and derivatives. It also specifies required citations to VNect (SIGGRAPH 2017) and *Monocular 3D Human Pose Estimation in the Wild Using Improved CNN Supervision* (3DV 2017). The archive is retained locally exactly as supplied, not offered as a public dataset mirror. Raw videos are not bundled. Recovery archives contain derived 2D/3D pose data, camera calibrations, logs and potentially upstream-derived code; review the applicable licenses and permissions before distributing them, including to a teammate. A private GitHub repo is not a substitute for authorization.

The complete course guideline PDF and historical report are also local-only. No original weights, raw dataset videos, full upstream repository checkout or CUDA environment are bundled. The notebooks provide acquisition/setup instructions. Review the upstream SkelSplat and MeTRAbs license terms and source attribution before publishing their code or any derived patches. The project does not grant a license to assets it does not own.

## Evaluation scope

Panoptic: 300 prespecified selected frames, 290 valid and optimized; both sequences. MPI: 200 selected S1/Seq1 frames, 199 accepted, development only. Phase 4 severe outlier stress: 16 paired GPU runs; CPU initialization-only results across 199 are reported separately. No claim of evaluating all MPI subjects or of exact original benchmark replication.

## Final Phase 6 and Phase 7 update

Phase 6: 720 attempted, 600 valid clean preparations, 325 completed pairs including 78 clean and all 247 valid stress pairs. Phase 6 results are reconstructed from rounded logs; the provided recovery is geometry-only. Phase 7 live execution evidence is unavailable. Original notebook exports include text outputs; inspect all outputs and derived results for redistribution permissions before publishing. The older referenced MPI toolbox and course PDF are not included in this clean final bundle.
