# Run order and recovery instructions

Use a fresh Kaggle GPU T4 session with Internet. Set notebook configuration as documented inside the actual notebook; notebook names were changed, not internal paths. Save Version with outputs and download each recovery archive before closing the session. Do not run all six blindly: prior experiments are historical evidence and do not need repeating for the course.

| Phase | Input / handoff | Output evidence |
|---|---|---|
| 1 | Fresh authorized Panoptic access; no old recovery needed | `local_only/recovery/phase_01/Panoptic_Reproduction_Recovery.tar.gz` (complete selected subset), `results/phase_01/` |
| 2 | `SkelSplat_Phase2_Recovery.tar.gz` in phase_02 private recovery (annotation development selection); authorized MPI videos | Real-MeTRAbs recovery reconstructed from Phase 3; see PROVENANCE.md; `results/phase_02/` |
| 3 | Reconstructed `SkelSplat_Phase2_Real_MeTRAbs_Recovery.tar.gz` in phase_02 | Original `SkelSplat_Phase3_Recovery.tar.gz`, `results/phase_03/` |
| 4 | Phase 3 original recovery | Results-only ZIP and exported `results/phase_04/`; full checkpoint not supplied |
| 6 | Fresh authorized MPI access; optional Panoptic recovery | `results/phase_06/` recovered from stdout. Supplied `MPI_Phase6_Recovery.tar.gz` is geometry-only, not a completed execution checkpoint |
| 7 | Private `MPI_Phase6_Recovery.tar.gz` geometry checkpoint; authorized MPI source videos | Run smoke test and save `MPI_Phase7_Demo_Recovery.tar.gz`; no executed output available yet |

The normal-condition Phase 6 run stopped at 650 GPU executions. The final report cell did not run, so the reconstructed CSVs are derived from rounded printed errors, not raw pose files. No need to redo the full experiment to recover scalar metrics. Phase 7 creates fresh demo examples, not replacements for historical Phase 6 pose files.

For laptop replay: `cd deployment`, create a virtual environment, install `requirements.txt`, run `python app.py`. The default archive location is `../local_only/recovery/phase_01/Panoptic_Reproduction_Recovery.tar.gz`. See deployment README for the live route and optional MPI archive.

All notebook copies have been validated as notebook JSON and compared byte-for-byte against source files. This packaging step does not rerun GPU experiments or validate live deployment.
