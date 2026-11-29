# SkelSplat research: robust multi-view 3D human pose estimation

Computer Vision course research project, Fall 2026 | Status as of 29 November 2026

## Research question

Can a geometry-based reliability gate and robust triangulation make the SkelSplat 3D pose initialization more resistant to inconsistent 2D camera observations? Our contribution is an initialization method, not a new network or renderer. SkelSplat was selected from three reviewed papers (SkelSplat, OnlineHMR, GAtFuN); only SkelSplat was implemented as the main baseline.

## Pipeline

Synchronized four-view RGB images → MeTRAbs 2D joint detections → calibrated DLT (baseline) or residual-gated robust triangulation (proposed) → identical SkelSplat Gaussian optimization within each comparison (500 iterations) → final 3D coordinates and MPJPE in millimeters. The gate uses fixed max >40px and median >15px residual thresholds, with robust subset selection and refinement. Ground truth is used for evaluation, not estimation.

## Start here

Read `tracker.md` for the complete experimental history. Run notebooks on Kaggle GPU with Internet and authorized data access. This is the canonical final numbering; original Notebook 05 is now Phase 1, so Phase 5 is intentionally omitted.

| Phase | Notebook | Status |
|---|---|---|
| 1 | [Baseline_reproduction_01.ipynb](notebooks/Baseline_reproduction_01.ipynb) | Executed: 290 valid Panoptic frames |
| 2 | [MPI_Dataset_testing_02.ipynb](notebooks/MPI_Dataset_testing_02.ipynb) | Executed: 199 development frames |
| 3 | [Robust_Initialization_03.ipynb](notebooks/Robust_Initialization_03.ipynb) | Executed: initial robustness ablation |
| 4 | [Failure_Analysis_and_Improvement_04.ipynb](notebooks/Failure_Analysis_and_Improvement_04.ipynb) | Executed: exploratory stress comparisons |
| 6 | [Independent_MPI_Robustness_06.ipynb](notebooks/Independent_MPI_Robustness_06.ipynb) | Partially executed: 325 pairs, all prepared stress pairs |
| 7 | [Live_Deployment_07.ipynb](notebooks/Live_Deployment_07.ipynb) | Prepared; executed Kaggle export not supplied |

Five original executed notebooks are preserved verbatim, including saved outputs. Phase 7 is the available runnable notebook, not an executed result. `docs/notebook_provenance.csv` records filenames, execution counts and hashes.

## Main results

Panoptic original-method subset: 290/300 valid scenes; DLT initial 18.488 mm, optimized 17.112 mm. Published reference 20.9 mm; different selection/checkpoint means no superiority claim or exact replication. Early MPI development: 18.533 mm on 199 frames; old configuration had disabled consistency loss and unverified optimization. Phase 4 synthetic outlier result (16 pairs) was exploratory: 47.073 → 23.169 mm, 50.78% reduction.

**Corrected Phase 6 validation (same S1/Seq1, new held-out frames, rounded notebook logs):**

| Condition | Pairs | Baseline (mm) | Proposed (mm) | Reduction |
|---|---:|---:|---:|---:|
| Normal | 78 | 27.763 | 26.850 | 3.29% |
| Camera outliers | 64 | 43.057 | 32.977 | 23.41% |
| Gaussian noise | 64 | 42.596 | 39.206 | 7.96% |
| Image occlusion | 57 | 31.893 | 31.580 | 0.98% |
| Low resolution | 62 | 30.174 | 29.317 | 2.84% |

The strongest supported finding is outlier robustness under synthetic camera-specific perturbations. There were negative individual cases, the clean sample is incomplete, and no full-dataset or cross-subject generalization claim is supported. The Panoptic and MPI metrics use different joint definitions/protocols; do not subtract them to claim domain degradation.

## Repository layout

- `notebooks/`: six canonical research notebooks, five executed and one prepared.
- `results/`: per-phase exports, reports, audits and Phase 6 reconstructed CSV evidence.
- `deployment/`: Gradio offline replay code, dependencies and launch guide. Live GPU inference is in Phase 7 notebook.
- `local_only/recovery/`: private recovery archives, excluded from Git.
- `docs/`: run order, provenance, redistribution precautions and file manifest.
- `tracker.md`: chronological research history, limitations and remaining work.

## Run / collaborate

See [reproducibility instructions](docs/REPRODUCIBILITY.md). For the immediate next task, run Phase 7 and save the executed export and demo archive. Offline replay supports the actual saved Panoptic predictions, not live inference. See [deployment instructions](deployment/README.md).

Before creating a repository, review source and dataset redistribution terms in [DATA_AND_LICENSES.md](docs/DATA_AND_LICENSES.md). The ZIP contains private recovery artifacts; `.gitignore` excludes them. Notebook outputs and other derived results should also be reviewed before any public release. A private repository alone does not override permissions. Do not publish the entire ZIP as a GitHub release.

Original SkelSplat paper: https://openaccess.thecvf.com/content/WACV2026/papers/Bragagnolo_SkelSplat_Robust_Multi-view_3D_Human_Pose_Estimation_with_Differentiable_Gaussian_WACV_2026_paper.pdf

Upstream code: https://github.com/laurabragagnolo/SkelSplat ; MPI data: https://vcai.mpi-inf.mpg.de/3dhp-dataset/ ; Panoptic data: http://domedb.perception.cs.cmu.edu/ . No raw videos, environment backup or model weights included.
