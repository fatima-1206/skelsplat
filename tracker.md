# Computer Vision Research Project Tracker

**Project:** Markerless 3D Human Pose Estimation and Motion Tracking  
**Updated:** 29 November 2026  
**Research objective:** Reproduce a published 3D human pose estimation baseline, evaluate its generalization to a new dataset, introduce a defensible methodological improvement, and demonstrate the improvement through controlled experiments for a prospective conference paper.  
**Current implementation focus:** SkelSplat, with CMU Panoptic as the original benchmark and MPI-INF-3DHP as the new dataset.

## Current handoff snapshot (29 November 2026)

**Read this first:** Sections 1–14 are chronological history, not the current checklist. Earlier statements that Panoptic is incomplete are superseded by the verified subset reproduction in section 11. The main experimental work is sufficient for a course-project submission subject to its stated limitations; Phase 7 live execution, qualitative demo exports, final report and slides remain to be confirmed/completed. The original paper's exact 20.9 mm benchmark was not reproduced under an identical frame/checkpoint protocol. No direct cross-dataset degradation claim is supported.

**Final repository order:** Phase 1 = historical Notebook 05 (Panoptic verified subset); Phase 2 = real-detector MPI development; Phase 3 = robust initialization ablation; Phase 4 = failure analysis and gated improvement; Phase 6 = corrected independent MPI evaluation; Phase 7 = deployment. There is no separate Phase 5 notebook in this final numbering because its verified reproduction becomes Phase 1. Five executed Kaggle notebooks retain their original outputs; the available Phase 7 notebook is a prepared version with no outputs, so live execution cannot be verified from supplied files.

## 1. Project background and objectives

The Computer Vision project studies **markerless 3D human pose estimation and motion tracking from standard RGB imagery**, including multi-view geometry and temporal modeling, without motion-capture suits or wearable markers. Our initial literature review compared three recent methods before selecting a practical baseline for implementation.

The objectives established for the project were:

1. **Literature and baseline selection:** Analyze three research papers, their architectures, datasets, experimental setups, metrics, contributions, limitations, and reproducibility.
2. **Original-paper reproduction:** Implement or execute one selected baseline on its original dataset, matching its preprocessing, inference, evaluation protocol, and published performance as closely as possible.
3. **New-dataset evaluation:** Run the *unchanged* baseline on a different human-pose dataset, recording generalization performance and failure cases.
4. **Methodological improvement:** Identify a specific limitation, propose and implement a targeted change, and explain its mechanism.
5. **Controlled comparison:** Evaluate baseline and proposed method on identical held-out inputs, report quantitative accuracy, speed and resource costs, and conduct ablations or robustness tests.
6. **Conference-paper preparation:** Produce an honest, reproducible experimental study with defensible comparisons, limitations, code, configs, result files, and a publishable research narrative.

**Core scientific rule:** A pipeline running successfully is not the same as reproducing a paper's published result. The official baseline must be reproduced or discrepancies documented before claiming superiority on its original benchmark. A new-dataset improvement must be measured against the unchanged baseline on the same new-dataset test cases.

## 2. Three baseline research papers selected

| Paper | Venue / year | Main idea | Role in our project |
|---|---|---|---|
| **SkelSplat: Robust Multi-view 3D Human Pose Estimation with Differentiable Gaussian Rendering** | WACV 2026 | Uses 3D joint-centered Gaussians and differentiable rendering to refine multi-view 3D pose estimates from 2D keypoints. | **Implementation baseline selected for the current experiment.** Original CMU Panoptic evaluation, then MPI-INF-3DHP adaptation. |
| **OnlineHMR: Video-based Online World-Grounded Human Mesh Recovery** | CVPR 2026 | Online 3D human mesh recovery with causal/streaming temporal processing and world-grounded estimation. | Literature baseline and reference for temporal consistency, online operation, and motion tracking. |
| **GAtFuN: Motion-Aware Graph Fusion Network for 3D Human Pose Estimation** | WACV 2026 | 3D pose estimation from 2D skeleton sequences using spatial and motion features with graph-based fusion. | Literature baseline and reference for spatial-temporal modeling and motion-aware improvements. |

**Selection history:** GAtFuN was considered as an implementation candidate in the initial planning. The hands-on research subsequently focused on **SkelSplat** because its multi-view pose estimation pipeline could be adapted and evaluated with available hardware and datasets. The two other papers remain relevant comparative literature, but we have **not** reproduced either paper's original benchmark.

SkelSplat official repository: https://github.com/laurabragagnolo/SkelSplat  
Original CMU Panoptic dataset: http://domedb.perception.cs.cmu.edu/  
New MPI-INF-3DHP dataset: https://vcai.mpi-inf.mpg.de/3dhp-dataset/

## 3. Our four experimental phases (user-defined A–D)

### Phase A: Reproduce the selected paper's original baseline

**Question:** Can we execute SkelSplat with the original method, original data, and original evaluation protocol, and obtain a result close to the published benchmark?

- Clone and freeze the official SkelSplat implementation and dependencies.
- Prepare the original **CMU Panoptic** data (`171204_pose5`, `171204_pose6`) and genuine synchronized camera images and calibration.
- Run the actual **MeTRAbs** detector on camera images. Do not substitute ground-truth 2D projections or ground-truth-assisted initialization.
- Validate 19-joint mapping, frame indices, camera coordinates, ground-truth separation and metric units.
- Perform original detection filtering and triangulation-based initialization, then optimize 3D poses with SkelSplat.
- Compute original-protocol **absolute MPJPE in millimeters**, preserve the per-scene results and compare with the reported **20.9 mm** four-camera CMU Panoptic result, provided the exact configuration and sample selection match.
- Document any remaining discrepancy rather than claiming success from merely executing the model.

**Current status: INCOMPLETE, NOT OFFICIALLY REPRODUCED.**

Progress from Colab:

- Authentic HD frames extracted for the four selected cameras of **both pose5 and pose6**.
- MeTRAbs model loaded with `coco_19` and genuine predictions confirmed for the first **500 frames per camera on pose5**. Pose6's full detector coverage was not established in the shared logs.
- For pose5, **440** four-camera-valid frames were identified and triangulation/geometry checks performed. This is a *subset* and not necessarily the original evaluation selection.
- The combined pose5/pose6 preprocessing runner was built and repeatedly repaired for GT paths, OpenCV projection arrays, and CUDA configuration.
- A CuPy compilation probe passed and SkelSplat entered its training code, but the first reported scene terminated because of a `training_report()` logging-variable error. A logging-only patch was proposed but no post-patch successful optimization or verified MPJPE is documented.
- Colab GPU runtime later disconnected. No official full benchmark result was saved and validated.

**Remaining gate:** Complete the exact original preprocessing/evaluation, successfully evaluate both sequences, compute correct MPJPE (mm), and compare to the publication under matched conditions.

### Phase B: Run the original baseline on a new dataset

**Question:** How does the *unmodified* SkelSplat method perform when transferred to **MPI-INF-3DHP**?

- Prepare MPI-INF-3DHP camera calibrations and genuine video frames.
- Map the dataset skeleton to the correct SkelSplat 19-joint semantics and verify physical units and projections.
- Use the actual image-based 2D pose detector for publication-quality cross-dataset testing.
- Apply the original initialization and SkelSplat optimization without inserting the proposed improvement.
- Evaluate a clearly specified, held-out subset and ultimately broaden across subjects/sequences, recording absolute and relative errors, time and failure cases.

**Current status: DEVELOPMENT BASELINE EXISTS, PUBLICATION-QUALITY CROSS-DATASET BASELINE INCOMPLETE.**

- The existing Kaggle MPI adapter processed **S1/Seq1** and identified **6,416 candidate frames**.
- Earlier annotation-assisted experiments evaluated **200 selected frames** with four views at **500 SkelSplat iterations**.
- A dedicated Kaggle baseline notebook was created: `Notebook_02_SkelSplat_MPI3DHP_Kaggle_Baseline.ipynb`.
- That clean result is **not** an image-based MeTRAbs cross-dataset generalization benchmark; anatomical correspondence and raw coordinate units remain unverified.

### Phase C: Propose and implement an improvement

**Question:** Can a targeted methodological change reduce errors or improve robustness without compromising fair comparison?

- Preliminary direction: **robust multi-view triangulation** under noisy/outlier-contaminated 2D observations, potentially extended toward **confidence-aware geometry and temporal consistency** if additional experiments justify it.
- Freeze the original SkelSplat optimizer and evaluation protocol where possible; change only the proposed module(s).
- Compare the proposed initialization/optimization strategy against standard initialization on exactly the same images, detections, cameras, frames and computational settings.
- Define the novelty relative to existing triangulation/RANSAC and other robust-pose methods; robust triangulation by itself may not be sufficient for a novel conference contribution.

**Current status: PRELIMINARY CONTROLLED EXPERIMENT COMPLETED, PROPOSED CONFERENCE CONTRIBUTION NOT YET VALIDATED.**

- An annotation-assisted **synthetic 2D noise** study compared `clean_baseline`, `noisy_baseline`, and `noisy_robust` on the same 200 MPI S1/Seq1 scenes.
- This is evidence about synthetic-noise robustness, not about real-detector generalization or improvement over the published CMU Panoptic score.

### Phase D: Compare, validate, analyze, and report

**Question:** Does the improved method outperform the reproduced baseline, and how reliably does the gain generalize?

- Evaluate original and improved implementations on **the same original benchmark** (CMU Panoptic) and on **the same new-dataset held-out cases** (MPI-INF-3DHP).
- Report paired absolute MPJPE in verified **millimeters**, relative error, per-joint/per-action error, failure rates, runtime, memory, and performance by number of views.
- Include ablations, multiple seeds where applicable, uncertainty intervals, severe outliers and failed cases.
- Avoid equating a subset evaluation with the complete published benchmark.
- Preserve artifacts, source revision, experimental configs, detector weights, exact train/test splits, logs and metrics for reproducibility.
- Prepare a conference-style paper with problem, literature, gap, method, experimental protocol, results, ablations, limitations and references.

**Current status: PRELIMINARY ANALYSIS EXISTS; FINAL CONFERENCE COMPARISON PENDING.**

## 4. Preliminary MPI-INF-3DHP results (not official reproduction)

The November 2026 Kaggle analysis completed 200 matched S1/Seq1 scenes for each of three configurations:

| Configuration | Completed scenes | Mean absolute error (raw units) | Mean relative error (raw units) |
|---|---:|---:|---:|
| Clean annotation-assisted baseline | 200 | 0.264932 | 0.266759 |
| Noisy observations, standard triangulation | 200 | 57.269934 | 83.323904 |
| Same noisy observations, robust triangulation | 200 | 49.024060 | 68.901541 |

The robust approach reduced **mean absolute raw error by 14.40%** relative to the noisy standard-triangulation baseline, a reduction of **8.245874 raw units**. This is a **preliminary controlled observation**, not a verified millimeter MPJPE improvement or proof of superior real-world generalization.

Files from that experiment include `summary.csv`, `all_results.csv`, `paired_comparison.csv`, `per_joint_summary.csv`, and `research_report.md`.

**Critical scientific limitations:**

- Phase A never produced a verified published-benchmark reproduction.
- The 19-joint MPI mapping to COCO19 is not independently validated.
- Raw coordinate error units cannot be labeled millimeters without a conversion audit.
- 2D noise was synthesized from annotation-assisted inputs, not sampled from real MeTRAbs detector errors.
- The 200-scene subset covers only part of S1/Seq1, not the complete MPI-INF-3DHP dataset.
- The large deterioration from clean to noisy results requires investigation, including the effect of triangulation outliers and frame/joint inconsistencies.

## 5. Immediate next actions and completion criteria

- [ ] Recover or regenerate the original Panoptic detector outputs and prepared sequences in a persistent location.
- [ ] Repair the remaining SkelSplat benchmark execution and run at least one original Panoptic scene end to end with verified units.
- [ ] Run a properly defined pose5/pose6 evaluation and produce an official-protocol baseline report; record any differences from the paper's reported 20.9 mm.
- [ ] Audit MPI-INF-3DHP joint mapping, camera frames, calibration, frame alignment and millimeter conversion.
- [ ] Generate real detector predictions on the new dataset and execute the unchanged SkelSplat baseline.
- [ ] Implement the improved method under a frozen paired evaluation protocol.
- [ ] Run both methods on original and new datasets, with ablations and robustness/failure analysis.
- [ ] Produce reproducibility package and conference-paper draft using validated figures only.

### Definition of success

The final study must support a statement of the form:

> We reproduced (or transparently quantified deviations from) the original SkelSplat evaluation, tested the original method on MPI-INF-3DHP under an equivalent real-detector input protocol, proposed a targeted robustness improvement, and demonstrated its effect through matched, reproducible, statistically supported evaluations.

**Do not claim:** “Our method outperforms the original SkelSplat paper's published score” unless both methods have been measured on the *same official benchmark and metric* and the new method's improvement is verified.

## 6. Academic coursework phases, separate from the A–D experimental plan

The original research course materials also describe:

1. **Academic Phase 1, Initial Literature Review and Research Gap Identification:** Study the three papers, summarize methods/results/limitations and articulate research gaps.
2. **Academic Phase 2, Extended Literature Review and Research Methodology Development:** Read additional research (approximately 8–10 papers), refine the research gap, and design an explicit implementation/evaluation methodology.
3. **Academic Phase 3, Research Implementation and Experimental Evaluation:** Implement preprocessing and the method, evaluate against baselines, visualize and analyze results, and perform comparative/ablation experiments.

These academic milestones are related to, but **not identical to**, the four experimental phases A–D defined above.

---

## 7. Progress update, 28 November 2026: real-MeTRAbs baseline, negative ablation, and combined Phase 3A–C/4

**Source of record:** `SkelSplat_Phase3_Recovery.tar.gz` uploaded 28 November 2026, inspected directly (490 members; Phase 2, Phase 3, 199-scene GT, real MeTRAbs 2D poses, calibration, initial poses, results and logs). This section supersedes the older statements in this tracker suggesting the real-detector MPI baseline has not been completed. Do not replace the archived experiment or fabricate a Panoptic original-benchmark result.

### Verified status from saved experimental artifacts

| Area | Measured status | Evidence / remaining concern |
|---|---|---|
| Selected methods | SkelSplat, OnlineHMR, GAtFuN | SkelSplat is the primary implemented baseline; the other two are research references, not implemented/reproduced here. |
| Phase A: Original CMU Panoptic paper reproduction | **Incomplete** | Pose5/Pose6 images and some MeTRAbs detections acquired, but no verified official-protocol 20.9 mm reproduction. |
| Phase B: Real detector on new dataset | **199 of 200 selected MPI-INF-3DHP S1/Seq1 scenes complete** | MeTRAbs `mpi_inf_3dhp_28` 19-joint subset, 4 cameras, mean absolute MPJPE **18.5333226 mm**; audited calibration, millimeter scale and joint correspondence. This is a subset result, not official MPI3DHP benchmark. |
| Phase C: Robust triangulation ablation | **199/199 complete, no demonstrated improvement** | Baseline 18.5333226 mm vs robust initializer 18.5494754 mm, mean delta **-0.0161528 mm**, 67 scenes improved and 132 worsened, bootstrap 95% CI [-0.317, +0.259] mm. This negative result must be reported. |
| Phase D: Final improvement and comparative evaluation | **In progress** | Require direct paired optimized predictions, controlled stress tests, statistical comparisons, and honest failure cases. |

### Major finding that changes priorities

**Phase 3A diagnostic, executed against the recovered 199-scene artifacts:** Initial 3D triangulation MPJPE and logged final SkelSplat MPJPE are nearly indistinguishable. Archived mean baseline initial 18.53332596 mm versus logged final 18.53332261 mm; archived mean robust initial 18.54947833 mm versus logged final 18.54947538 mm. Maximum absolute difference across the 398 scene/method comparisons was about **0.00005057 mm**. This warrants an actual **optimized 3D coordinate and gradient audit**. The value discrepancy alone does *not* establish that gradients were broken. Do not claim optimization itself improves poses until verified.

### New combined Kaggle notebook (prepared 28 November)

`Notebook_04_Phase3ABC_and_Phase4_Combined_Kaggle.ipynb`, **25 cells**, uses only the uploaded Phase 3 archive. Its phases:

1. Restore original Phase 2 and Phase 3 real-detector inputs, geometry, initializations, logs and 199 matched baseline results.
2. Phase 3A numerical audit of initial-versus-reported-final MPJPE, writing `optimization_audit.csv` / `phase3A_audit.json`. An actual in-training gradient/final-position audit remains open.
3. Phase 3B reproducible predeclared failure conditions applied to the **real measured 2D detector outputs**: no perturbation, 6 px Gaussian, one-camera 80 px outliers on 25% of joints, single-view dropout on 25% of joints. Fixed seed 20261128, all 199 scenes, no cherry-picking.
4. Phase 3C outlier-triggered reliability-aware robust initialization, activated by a fixed observation-only reprojection gate (max >40 px and median >15 px). This is **an ablation/prototype, not an established novel method or guaranteed improvement**. Do not use GT in hypothesis selection.
5. Phase 4 full paired triangulation geometry comparison across 199 scenes, confidence intervals and failure-case list. GPU clean SkelSplat follow-up is 199 scenes, plus prespecified 16 scene per stress condition per method for Gaussian and outlier tests; checkpoint after every scene. Actual GPU experiments must execute on Kaggle to report optimized-model results.
6. Export reports, CSVs, initializer 3D demo data, and a resume tarball. **Do not label initializer arrays as final optimized 3D coordinates.**

### Independently executed CPU preflight (28 November, on actual archived inputs)

The notebook's archive restore, 199-scene numerical audit, geometry tests, 796 paired stress comparison rows, and CPU Phase 4 summary ran successfully in a local test. Reported below are **initializer-only** MPJPE in verified millimeters. No new SkelSplat GPU evaluation was executed in this preflight.

| Input condition | Standard 4-view DLT init, mm | Outlier-gated robust init, mm | Baseline minus candidate | Meaning |
|---|---:|---:|---:|---|
| Clean real detector | 18.5333 | 18.5834 | -0.0501 mm | Candidate slightly worse, do not claim clean improvement. |
| + Gaussian 6 px | 25.7601 | 25.8136 | -0.0536 mm | No noise benefit established. |
| One-camera 80 px outlier on 25% of joints | 42.1127 | 21.9696 | **+20.1431 mm** | **47.83% initializer-error reduction** in this *synthetic stress condition*. 194 scenes improved; paired comparison over all 199. |
| One-camera joint dropout on 25% of joints | 19.0214 | 19.0715 | -0.0501 mm | Candidate slightly worse. |

These preflight findings provide an honest, **condition-specific** improvement story for a CV course project: the technique helps large per-camera outliers but does not improve clean, Gaussian, or dropout inputs. Must be tested with actual SkelSplat GPU evaluation before claiming the *optimized* 3D pose improves. Robust weighting, RANSAC and hypothesis selection are prior art, not inherently conference-level novelty. This 199-frame S1/Seq1 subset is not a full held-out MPI dataset.

### Immediate execution checklist, as of 28 November

- [x] Archive recovered and geometry-only combined notebook validated locally.
- [x] Baseline Phase B real MeTRAbs: 199-scene 18.533 mm MPJPE.
- [x] Original robust-initializer Phase C negative ablation accurately documented.
- [x] Phase 3A numerical effect diagnostic against actual saved archive.
- [x] Phase 3B/3C fixed-seed CPU geometry stress preflight, without GT as a runtime estimator input, but the activation thresholds were tuned during development.
- [ ] Run notebook in Kaggle with Phase 3 recovery attached, GPU enabled and disk space monitored.
- [ ] Evaluate Phase 3C optimized SkelSplat on same clean 199 scenes; check whether degradation persists.
- [ ] Run prespecified matched stress GPU subsets and paired Phase 4 evaluation, save all logs/results.
- [ ] Instrument actual optimizer and export final optimized 3D positions and gradient/step diagnostics. Existing logs only contain errors.
- [ ] Build a truthful offline Gradio demo from saved **initializer** predictions and metrics, adding optimized predictions only after exporting them.
- [ ] Prepare dataset split and failure-case provenance, code archive, README, paper/report PDF, and final slides.

**Course deadlines:** implementation/models/dataset by **2 Dec 2026**; PDF report by **3 Dec 2026**; slides and live demo **4 Dec 2026**. The instructor requires documented baseline, failure analysis, targeted improvement, quantitative/qualitative comparisons, end-to-end demo and reproducible submission. No false claims or cherry-picked results.

**Persistence rule:** Update and reissue `tracker.md` after each subsequent supplied result. This file is a project artifact, not an independently running background tracker; future chat turns require updating it with new evidence.

**Research-integrity correction:** The 40px/15px activation thresholds were revised during local preflight after observing performance on these same 199 frames. Accordingly the 47.83% outlier-stress improvement is an **exploratory development-set finding**, *not* an independently validated holdout improvement. All scene-level results are still included. Freeze this gate and evaluate on new subjects/sequences/seeds before claiming generalization or publication-level significance.


---

## 8. Confirmed GPU Phase 4 completion, 28 November 2026

**Evidence inspected:** executed `notebook703dfd5000 (1).ipynb`, `phase4_gpu_summary.json`, `gpu_results.csv`, `phase4_gpu_paired.csv`, `research_report (2).md`. These results supersede prior pending GPU-status statements in Section 7. The original SkelSplat published CMU Panoptic benchmark remains unreproduced.

### Fixed-subset optimized MPJPE results (verified from exported summaries and paired CSV)

| GPU evaluation condition | Paired scenes | Baseline MPJPE, mm | Gated robust initializer MPJPE, mm | Baseline minus candidate, mm | Relative benefit | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| Clean real MeTRAbs | 199 | 18.533323 | 18.583421 | -0.050098 | -0.2703% | Candidate slightly worse in aggregate; 198 unchanged, one substantial regression at scene 175 (-9.9695 mm); no clean improvement claim. |
| Gaussian 6px | 16 | 27.880819 | 27.880819 | 0.000000 | 0.00% | All 16 pairs unchanged. |
| One-camera outlier 80px | 16 | 47.072750 | 23.169119 | +23.903631 | **+50.7802%** | All 16 improved; paired bootstrap 95% CI for reduction **[18.453898, 30.074778] mm**. |

**Research scope:** This is optimized-model reported metric comparison for a prespecified 16-scene synthetic outlier GPU subset, based on real image-derived MPI S1/Seq1 MeTRAbs detections. It is not the full dataset, not natural detector failures, not a general accuracy improvement, and not a published Panoptic benchmark reproduction. Geometry gating thresholds were tuned on development examples; new data/seeds needed for independent validation. In the clean result, a single scene accounts for the entire mean degradation and needs case study; do not conceal it. The optimizer's final coordinate changes are still unaudited, because nearly identical initial and final MPJPE may indicate no measurable optimizer effect.

### Confirmed exported artifact properties

- `gpu_results.csv`: 263 rows, with per-condition, method, scene, MPJPE, initialization MPJPE, runtime and original Kaggle log path. Clean candidate 199 rows; Gaussian and outlier stress 16 × 2 each; clean baseline loaded from Phase 2 and used as matched reference.
- `phase4_gpu_paired.csv`: 231 pairs, clean 199, Gaussian 16, outlier 16.
- `phase4_gpu_summary.json` and `research_report (2).md`: combined outcome summaries and explicit limitations.
- Executed notebook ended with export code for demo artifacts. Verify that the downloaded recovery tarball actually contains the joint coordinates and demo files before building a replay app. **Initializer positions must not be presented as saved final optimized positions.**

### Submission execution priority (28 Nov, first deadline 2 Dec)

1. **Archive integrity and demo data**: save a Kaggle notebook version with outputs, download complete Phase 4 recovery, verify its files (per-scene candidate/GT/init arrays and baseline reference). Make offline demo that truthfully displays baseline/candidate *initializers* or saved real final predictions only if available.
2. **Critical optimization diagnostic**: compare actual final joint coordinates to initialized joints using source instrumentation; check gradient norms and displacement. If changes are essentially zero, state that SkelSplat optimization had negligible measurable effect and do not attribute measured gains to Gaussian optimization.
3. **Failure-analysis figures**: select examples by transparent criteria (e.g. all 16 stress scenes, median case, worst-case, and scene 175 clean regression); plot 3D skeleton overlays and MPJPE; do not cherry-pick.
4. **Package code and data**: baseline and improved implementations, configuration/seed, split definitions, setup/install README, provenance, model/detector source, dataset download steps, stress test code, results and logs. Submission **2 Dec 2026**.
5. **Report PDF**: abstract, paper background, methods, camera and joint mapping, error metrics, stress protocol, all results including negative experiments, ablations, limitations, citations; submission **3 Dec 2026**.
6. **Presentation + standalone Gradio demo**: side-by-side view of real selected frames, 3D joint overlays, actual recorded per-scene scores and conditions. Use saved replay mode if Kaggle unavailable, openly described as replay, not new live GPU inference; due **4 Dec 2026**.
7. **Conference extension after course**: held-out subjects/sequences and stress seeds, official CMU Panoptic reproduction, validated optimized 3D predictions, novel uncertainty-aware loss rather than existing robust triangulation alone.

**Current deliverable status:** Phase 3A numerical audit, Phase 3B controlled initializer stress, Phase 3C geometric gate and Phase 4 paired GPU evaluation all executed. Gradio demo, prediction provenance verification, final submission package, report and slides remain outstanding.

---

## 9. Recovery priorities revised, 28 November 2026

The project owner requests renewed original-baseline reproduction and at least approximately 10% coverage of MPI S1/Seq1 before Phase 5. This supersedes the previous recommendation to immediately begin the demo. Keep all prior results as exploratory/development evidence, not as proof of exact reproduction.

### Newly confirmed methodological discrepancies

- Official paper Table 3: four-camera CMU Panoptic absolute MPJPE 20.9 mm, MeTRAbs 2D observations, triangulated initialization, cameras 1, 2, 10, 13. Official README identifies pose5 and pose6. Sources: https://openaccess.thecvf.com/content/WACV2026/html/Bragagnolo_SkelSplat_Robust_Multi-view_3D_Human_Pose_Estimation_with_Differentiable_Gaussian_WACV_2026_paper.html and https://github.com/laurabragagnolo/SkelSplat/blob/main/dataset_tools/README.md . Exact paper evaluation frame selection and detector checkpoint still require confirmation.
- Official repository `configs/panoptic.yaml` defaults include 500 iterations, four-view accumulation, `3D_length_consistency`, and `lambda_consistency=1e-5`. Executed Phase 2 and Phase 4 notebooks instead explicitly use `training.consistency_loss=none`. Thus earlier MPI numbers refer to an adapted configuration, not an exact official baseline. Restore the original loss where anatomically appropriate, verify camera/joint conventions and numerical scale, and rerun both methods under identical corrected settings. Reference: https://github.com/laurabragagnolo/SkelSplat/blob/main/configs/panoptic.yaml . Repository defaults are not proof of the exact paper experiment settings.
- Upstream `train.py` calculates logged joint error before the optimizer step in the accumulation block. Use independently computed MPJPE from saved final Gaussian centers after the final update; export coordinates, gradients, initial/final positions and losses. Reference: https://github.com/laurabragagnolo/SkelSplat/blob/main/train.py . This observation does not explain the negligible changes by itself.
- Published 20.9 mm vs MPI development 18.533 mm cannot establish degradation. Use a common anatomically valid joint set, identical metric, protocol and verified units for direct comparison, separately report each dataset's native metric, and avoid causal attribution of between-dataset differences.

### Recommended revised execution gates (not yet executed)

1. Build a storage-conscious, resume-safe Panoptic reproduction notebook: detector first in preinstalled Kaggle Python; only one video staged at a time; no full JPEG extraction; persist frame IDs, 2D detections and provenance; release detector cache only after saving verified outputs; then install/reuse pinned SkelSplat CUDA environment, clear installation caches safely, measure actual free space and stop early if insufficient. Separate saved Kaggle stages/sessions if needed. No GT as estimator inputs. Verify the official evaluation protocol and use both sequences; a prespecified balanced subset is a partial reproduction only.
2. Instrument 5–10 representative scenes before any large run. Verify gradients, actual Gaussian-center updates, heatmap/projection alignment, units, loss configuration and independently calculated final MPJPE; use perturbed initialization as a diagnostic without claiming the paper's metric from it. If updates are effectively zero, investigate before scaling.
3. Run the original benchmark configuration on a balanced, documented pose5/pose6 subset first, then the full official evaluation set if feasible. Never manufacture a 20.9 mm match. Record published result, our measured result, gap and protocol differences explicitly.
4. Expand MPI evaluation to **642 new accepted frames** from S1/Seq1 (10% of 6,416, rounded up), excluding the previous 200 development selections if feasible; use predetermined temporal sampling and reserve order, track every rejection, freeze candidate thresholds, and ideally add a separate subject/sequence. 600 frames is about 9.35%, not 10%. Existing results remain development only. Do not claim 10% of entire MPI dataset.
5. Rerun corrected baseline and candidate on the same held-out frames and prespecified stress subset (64–100 pairs if resources permit); report clean, Gaussian noise and camera-outlier conditions, negative cases, runtime, coverage, and temporal-block uncertainty where possible. Save true final poses for the demo. Report DLT-only vs original SkelSplat, always-robust vs gated initializer as ablations. Existing 50.78% result is a 16-pair development-set synthetic stress result; it is not a guarantee.
6. Preserve time for package/report/demo due 2/3/4 Dec. If resources prevent full official reproduction, explicitly submit a partial reproduction plus validated held-out MPI experiment rather than claim completion. Phase 5 can begin once actual validated predictions are available; no need to wait for all conference extensions.

### Resource budget evidence

`gpu_results.csv` contains 263 completed Phase 4 runs; the 199 clean candidate runs averaged 18.22 s/scene, the stress groups about 18.15–18.20 s/scene. At the same observed speed, 642 baseline plus 642 candidate runs would take about 6.5 GPU-hours for the optimization loop alone, excluding detector inference, installation, data I/O, diagnostic and stress runs. Actual time may vary; Kaggle GPU availability and quota remain constraints. These are workload estimates, not a completion promise. Avoid reinstalling multiple large environments in a single 19.5 GiB writable volume.

---

## 10. Notebook 05: Storage-efficient CMU Panoptic reproduction attempt (28 Nov 2026)

User prioritizes original baseline reproducibility before additional MPI evaluation or deployment. Created `Notebook_05_Storage_Efficient_SkelSplat_Panoptic_Reproduction_Kaggle.ipynb` (20 cells / 10 code cells). The notebook uses the same recorded SkelSplat revision as the executed Phase 2/4 notebooks (`16ed180b99c47c565d27256370a8eb9a97f87ae6`), with original Panoptic 500-iteration, four-view gradient accumulation and enabled 3D length-consistency configuration. No modification to the optimization algorithm. Instrumented sibling training script exports actual final Gaussian centers, initial centers, GT, sampled gradient norms and loss, independently computes post-update absolute MPJPE and saves each scene. The logging-only instrumentation preserves the original train.py. Diagnostic gate checks three evenly spaced valid scenes per sequence for finite gradients and actual position updates (max displacement >0.01 mm; engineering threshold, not authors' requirement). If gate fails, archive the evidence and investigate instead of running hundreds of scenes blindly.

Storage plan: stream official annotation tar into compact NPZ, reuse preinstalled Kaggle TensorFlow/Hub in a separate subprocess, decode selected genuine video frames without saving JPEGs, one MP4 at a time, checkpoint and remove each successful video, release dedicated detector cache before installing single pinned CUDA environment, no-cache pip and conda cache cleaning, delete run-specific Hydra output only after exported pose verified. Save Version with outputs after detector stage; restore original `Panoptic_Reproduction_Recovery.tar.gz` (or extracted equivalent) if session ends. Environment installation peak is not measured in actual Kaggle and can still exceed available quota. Default 150 evenly spaced single-person annotation frames per pose5/pose6 sequence (300 attempted, fewer accepted when missing detections). Set `FRAMES_PER_SEQUENCE=None` in fresh workspace for all eligible frames. Neither mode proves exact authors' frame list or checkpoint, and full mode is expensive. No GT-derived estimator input; native COCO19 ordering and mm conversion checked by calibration and loader, plus upstream DLT cross-check. Exact original benchmark result 20.9 mm remains **unreproduced** until valid measured results and protocol comparison. Do not interpret Panoptic vs MPI native MPJPE as directly comparable degradation.

Local validation completed: notebook schema, all 10 Python cells and 2 embedded worker scripts compile; synthetic 19-joint four-camera DLT reconstruction in mm error ~8.3e-11 mm; logging instrumentation insertion tested against source anchor fixture and original file remained unchanged. Not executed end-to-end with Kaggle GPU, real video downloads, actual pinned loader or detector weights in this environment. Next: user runs Notebook 05; save recovery after detection and audit. Collect `runs/reproduction_summary.json`, `runs/optimizer_audit.json`, `runs/results.csv`, `runs/research_report.md`, and archive. Use observed optimizer diagnostics before considering 642-frame MPI extension; course deadlines 2/3/4 Dec remain.

---

## 11. Notebook 05 executed: verified Panoptic subset reproduction (28 November 2026)

**Status:** Completed local reproduction of the core original SkelSplat methodology on a documented balanced Panoptic subset; exact published benchmark reproduction remains unverified. Evidence: `notebook703dfd5000 (2).ipynb`, `results (1).csv`, `research_report (3).md`, `Panoptic_Reproduction_Recovery.tar.gz`.

### Measured results

| Sequence | Attempted | Four-view valid / optimized | Initial DLT MPJPE (mm) | Final MPJPE (mm) | Within-sample reduction |
|---|---:|---:|---:|---:|---:|
| 171204_pose5 | 150 | 146 | 18.320916 | 16.838354 | 8.09% |
| 171204_pose6 | 150 | 144 | 18.657775 | 17.389399 | 6.80% |
| Combined | 300 | 290 | 18.488184 | 17.111976 | 7.44% |

- 290 unique scene records; 290/290 accepted scenes optimized, 10/300 attempted excluded by four-view validity. 233/290 scenes improved, 57 worsened. Mean final MPJPE 17.111976 mm; median 14.585604 mm. Mean optimization runtime 19.46 s/scene (includes per-scene execution overhead).
- Published Table 3 reference 20.9 mm; measured local subset result is numerically 3.788 mm lower (18.12%), **not** evidence of outperforming published SkelSplat: frame selection, detector checkpoint and exact paper settings not confirmed. Archive summary explicitly sets `exact_published_reproduction_verified=false`.
- Configuration: pinned commit `16ed180b99c47c565d27256370a8eb9a97f87ae6`, four cameras 00_01/00_02/00_10/00_13, uniform sampling across finite single-person annotations, real MeTRAbs `metrabs_l`, 5 augmentations, native COCO19, highest detector box score, zero-based video origin, original default loss retained (including length consistency). Detector tree SHA256 and TF/Hub versions in provenance.

### Independent artifact audit (executed locally on uploaded archive)

- All 290 saved NPZs contain initial, final and GT arrays of shape (19,3), sampled gradients/losses and frame IDs. Recomputed mean Euclidean 3D errors from all NPZ coordinate arrays match both initial and final CSV MPJPE exactly (maximum discrepancy 0.0 mm at stored precision). Six-scene optimizer gate passed 6/6. All 290 scenes have nonzero recorded maximum gradient norm; smallest 0.00013749. Mean joint displacement across scenes 4.1502 mm; minimum scene mean 1.4415 mm. Thus actual Gaussian optimization is confirmed on Panoptic, unlike previous unverified MPI optimization. No claim that this resolves MPI optimizer behavior automatically.
- Preserve `Panoptic_Reproduction_Recovery.tar.gz`: it contains final poses, GT, initialization, logs, calibration, genuine detector outputs, instrumentation diff, configuration and provenance. These are usable for a truthful offline Panoptic visual demo.

### Next work (supersedes earlier incomplete Panoptic status)

1. **Notebook 06 corrected MPI baseline and candidate:** verify anatomically appropriate consistency loss and coordinate scale, instrument actual final Gaussian centers exactly as in Notebook 05; run a small optimizer gate before expansion. Use 642 new temporally distributed accepted S1/Seq1 frames where feasible, excluding development frames; freeze gating thresholds and record rejects. If quota is limited, first rerun the existing 199 frames with corrected settings and report the actual scope.
2. Compare Panoptic and MPI only on harmonized anatomical joint definitions, units, metric and settings; native COCO19 Panoptic 17.112 mm and earlier MPI28-subset 18.533 mm are not directly comparable and cannot establish degradation. Earlier MPI runs disabled consistency loss and have unverified final-coordinate updates. Keep old 50.78% outlier improvement as exploratory until corrected independent comparison is measured.
3. Rerun baseline and gated robust variant on identical independent stress-test scenes, save actual final predictions, report clean and stress outcomes and failure cases. Then demo and submission. Deadlines 2 Dec implementation/dataset, 3 Dec report, 4 Dec presentation/demo. Do not sacrifice required demo/package to pursue exhaustive paper replication if GPU quota/time does not permit.

---

## 12. Phase 6 prepared: extended MPI validation and robustness (28 November 2026)

**Status: notebook generated and locally checked; new real-image inference and GPU results are pending.** `Notebook_06_Extended_MPI_Independent_Robustness_Validation_Kaggle.ipynb` (21 cells / 10 code cells). This follows the verified Panoptic subset rather than treating the old MPI results as final. User agreed to Phase 6 before deployment.

- Independent frame holdout: S1/Seq1, 642 accepted frames targeted (10.01% of 6,416 annotations); 720 predetermined attempts with a uniform primary and reserve. The exact 200 development selections and per-camera offsets (0, 0, -1, 0) are embedded from the Phase 3 recovery, excluding all previous selections. Four genuine MeTRAbs views and native MPI28 index-matched 19-joint subset. This is same-subject/same-sequence held-out evaluation, not an independent subject or full official MPI benchmark. 64 fixed clean-valid stress frames from a preselected subset of 80 primary frames.
- Shared MPI compatibility corrections: serialize calibration translations in cm (t_mm/10) to match the pinned upstream Panoptic triangulator, preserve canonical XYZ in mm, verify loader scales and upstream DLT, transform 2048x2048 native observations and K to 1920x1080 with an isotropic letterbox, keep native pixels for frozen gate. Earlier stored MPI calibration was in mm, a likely contributor to projection/optimizer mismatch; actual Phase 6 GPU audit must establish correctness. Both variants use an explicit MPI-anatomical mean absolute symmetric limb length difference (upper/lower arms, thighs/shins), original configured coefficient 1e-5, and identical 500-iteration renderer and other optimization settings. This is an adaptation of the length-consistency principle, not a claim that the original COCO19 loss is unchanged. No ground-truth input to estimation or regularization.
- Candidate: Phase 4 geometry-gated robust DLT initialization, fixed max >40px / median >15px residual trigger, exact subset scoring/weights/soft-L1 refinement; no holdout tuning. Baseline unweighted DLT. Both share observations. Conditions: clean 642; 64 paired attempted each under 6px Gaussian, 80px camera-specific perturbations on 25% of joints, one-view synthetic image occlusion centered on detector box, and all-view 4x downsampling followed by upsampling before actual MeTRAbs. Report failed detections separately and count clipped synthetic coordinates; no clean imputation for failed image conditions. Note previous 'single-camera outliers' implementation is per-joint camera-specific, not a fixed whole-camera image failure.
- Audit 3 clean + 3 outlier pairs and same-initializer control if needed. Require nonzero rendering-only and total gradient, positive visible Gaussian count, >0.01mm max actual displacement, actual saved final XYZ and 500 iterations. Stop before scaling if audit fails. Preserve actual final and GT, paired final errors, initial-only ablation, common14 and root-relative errors, matched clean-to-stress degradation, temporal-block bootstrap intervals, failures and coverage, qualitative plots (worst/median/best delta) and demo references. Optional Panoptic archive computes descriptive common14 reference, not a controlled cross-dataset degradation estimate.
- Storage and compute: native Kaggle TF subprocess, process one AVI at a time from official archive, no JPEG extraction, checkpoint per camera, delete dedicated model cache and temporary videos before installing original pinned CUDA environment. No prior input archive needed for fresh run; optional authorized raw files or `Panoptic_Reproduction_Recovery.tar.gz` for reference. Save `MPI_Phase6_Recovery.tar.gz` and attach to fresh session to resume. Default `MAX_NEW_RUNS=650` actual new GPU executions/session; stress pairs prioritized, then full clean. If audited deterministic same-init controls agree within 0.001mm, reuse exact identical initializer output and label it as reuse, not independent GPU execution. Otherwise run both. Worst-case 1,796 runs (~9.7 hours at previous Panoptic 19.46s/scene), excluding setup and detector inference; actual speed/quotas unknown. Do not assume 642 accepted or every stress pair completes.
- Local checks: nbformat/schema and all 10 code cells compile; detector and loader worker scripts compile; CPU fixture exercised calibrated DLT, fixed candidate, letterbox, paired dataset assembly, coverage and empty-result summary using actual archived calibration with synthetic observation fixtures (not research measurements); instrumentation insertion compiled against exact upstream source recovered by reversing verified Notebook 05 instrumentation diff, original source unchanged. Actual MPI downloads, TF stress inference, pinned loader and CUDA renderer not run locally. Old 50.78% remains exploratory until new results are obtained.

Next: run Notebook 06 on Kaggle T4 with Internet, save recovery after detector and GPU stages. Collect `runs/phase6_summary.json`, `runs/research_report.md`, `runs/results.csv`, `runs/paired_results.csv`, `runs/optimizer_audit.json`, `runs/matched_clean_vs_stress.json`, and `MPI_Phase6_Recovery.tar.gz`. If session budget stops execution, run summary then resume with same config. Review results before Gradio. Submission deadlines remain Dec 2 implementation/data, Dec 3 report, Dec 4 demo/presentation.

---

## 13. Phase 6 executed: partial evaluation and log-only recovery (29 November 2026)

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

---

## 14. Phase 7 prepared: live deployment and offline visualization (29 November 2026)

User recovered `MPI_Phase6_Recovery.tar.gz`. Direct inspection confirms it contains `config.json`, `selection.json`, `development_selection.json`, `geometry.npz` (720 selected rows; GT, annotations, K/R/t, frame IDs), and `source_geometry_audit.json`. Its `detections/`, `prepared/`, `logs/` and `runs/` directories have no files. It is an early geometry checkpoint, not the completed Phase 6 archive. The recovered 325 paired log-derived results remain the historical quantitative evidence. No final Phase 6 poses are recoverable from this archive.

Prepared `Notebook_07_SkelSplat_Live_Demo_Kaggle.ipynb` and `Phase7_SkelSplat_Demo.zip`. Eight predetermined frames evenly selected from the recovered image-stress selection: 200, 1062, 1925, 2788, 3738, 4601, 5464, 6415. No outcome-based selection. Raw MPI source images must be retrieved from authorized dataset access; camera video offsets preserved. Each live click runs MeTRAbs on four actual decoded images, applies selected Phase 6 condition, computes frozen DLT/gated initializations, verifies loader coordinates and uses the identical audited 500-iteration SkelSplat MPI adapter for both. Independently computed final MPJPE and actual pose plots, gradient checks, montage and fresh prediction export. Gradio UI, direct notebook fallback, optional authenticated share tunnel (only if authorized), and separate offline CPU replay app. No full Phase 6 rerun. `MPI_Phase7_Demo_Recovery.tar.gz` produced by successful live execution is required for offline MPI pose replay. Panoptic 290 saved poses already work in replay; original Phase 6 metrics are clearly historical.

Local checks passed: notebook syntax/schema and worker compilation; CPU synthetic projection test with actual recovered camera geometry; genuine Panoptic archive loaded all 290 saved predictions, Plotly figure produced and Gradio Blocks constructed. Full real GPU execution, raw video download and live interface access remain pending. Deployment is not yet verified. After successful live smoke test, save the recovery, test at least normal and outlier cases, and proceed directly to final report, presentation and submission. Do not publish restricted dataset-derived archives in Git.


---

## 15. Final GitHub handoff and naming convention (29 November 2026)

The team requested a clean repository containing the actual Kaggle notebooks, not obsolete setup drafts. Repository names map to the execution history below. Original notebook JSON and saved outputs are preserved byte for byte; renaming does not modify code, output, internal headings or original archive names. In particular, Notebook 06's original header says not yet executed, but its saved outputs establish partial execution.

| Final phase | Notebook | Evidence / outcome |
|---|---|---|
| 1 | `Baseline_reproduction_01.ipynb` | Historical Notebook 05; 290/300 Panoptic scenes, 17.112 mm vs initial 18.488 mm; optimizer audit passed. Published 20.9 mm is reference only. |
| 2 | `MPI_Dataset_testing_02.ipynb` | 199/200 S1/Seq1 real MeTRAbs scenes; 18.533 mm; developmental configuration with disabled consistency loss and unresolved optimizer behavior. |
| 3 | `Robust_Initialization_03.ipynb` | 199 matched frames; 18.533 to 18.549 mm; -0.09% relative reduction, no clean benefit. |
| 4 | `Failure_Analysis_and_Improvement_04.ipynb` | Gated robust initialization; 47.073 to 23.169 mm, 50.78% exploratory reduction on 16 outlier pairs; clean and Gaussian essentially unchanged. |
| 6 | `Independent_MPI_Robustness_06.ipynb` | Corrected calibration and anatomical consistency; optimizer audit passed; 650 executions, 325 pairs, incomplete clean evaluation. |
| 7 | `Live_Deployment_07.ipynb` | Gradio and offline replay prepared; supplied file has zero executed cells. Live GPU smoke test and recovery not yet evidenced. |

### Consolidated Phase 6 evidence

| Condition | Paired frames | Baseline mm | Gated mm | Reduction |
|---|---:|---:|---:|---:|
| Clean | 78 | 27.763 | 26.850 | 3.29% |
| Synthetic camera outliers | 64 | 43.057 | 32.977 | 23.41% |
| Gaussian noise | 64 | 42.596 | 39.206 | 7.96% |
| Synthetic image occlusion | 57 | 31.893 | 31.580 | 0.98% |
| 4x downsampling | 62 | 30.174 | 29.317 | 2.84% |

The 23.41% outlier reduction is the main corrected result, not the exploratory 50.78%. The method uses residual-triggered robust triangulation in initialization, not a new network architecture. Both methods share the MPI-adapted optimizer. The 642-frame target was optional for coursework, and not achieved: 720 selected, 600 valid clean preparations, 78 optimized clean pairs. All prepared stress pairs completed; report excluded detections. No uncertainty estimates from full precision poses or statistical significance claim. The supplied Phase 6 archive is only the geometry checkpoint (empty results/detections); log-derived scalar CSVs are separate. No original Phase 6 pose reconstruction from scalar metrics is possible.

### Course completion and next actions

- Baseline methodology on selected original-dataset subset, new-dataset testing, failure analysis and targeted improvement: addressed. Corrected paired quantitative validation: addressed on available samples. Exact full published reproduction and full MPI coverage are not claimed.
- Qualitative comparison: use real Panoptic saved poses or fresh MPI Phase 7 outputs, clearly label demo cases. Offline replay alone does not meet the live inference requirement.
- Run `notebooks/Live_Deployment_07.ipynb` on Kaggle GPU with the private Phase 6 geometry archive. Test normal and outlier conditions, record actual output, save `MPI_Phase7_Demo_Recovery.tar.gz` and download the executed notebook. Then replace the prepared Phase 7 notebook with that executed export; retain provenance.
- Final research paper, presentation and submission remain. Deadlines from course guidelines: Dec 2 implementation/data, Dec 3 report, Dec 4 presentation/live demo. Avoid a full Phase 6 rerun just for optional extra coverage.
- Private recoveries and dataset-derived artifacts must stay out of Git pending license review. The final ZIP includes local-only archives for authorized recovery. Phase 4 full archive absent; Phase 2 real-detector archive reconstructed from Phase 3; Phase 7 executed export absent.

See `README.md`, `docs/notebook_provenance.csv`, `docs/REPRODUCIBILITY.md`, per-phase results, and `deployment/README.md` for the handoff.
