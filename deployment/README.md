# SkelSplat Phase 7 | Live deployment and offline replay

## What this package delivers

- **Live GPU demo:** `../notebooks/Live_Deployment_07.ipynb`. Runs actual synchronized MPI S1/Seq1 images through MeTRAbs, native-pixel DLT and frozen gated robust DLT, and the same corrected MPI SkelSplat optimizer (500 iterations per variant). Displays four camera images, 2D joints, ground truth and final baseline/improved skeletons, independently computed MPJPE and wall time. Ground truth is used for evaluation, not the estimator. Both methods share the same MPI adapter and regularizer.
- **Local offline viewer:** `app.py`, `demo_ui.py`, `requirements.txt`. Uses real saved Panoptic outputs (290 scenes) immediately and can replay saved MPI Phase 7 comparisons once a successful live run has been exported. Does not perform inference on the laptop.
- **Historical research evidence:** `phase6_recovered_summary.csv`, rounded from executed Phase 6 notebook logs (325 paired comparisons, incomplete clean evaluation). These values are not demo predictions.
- **Private data artifacts:** the original supplied Phase 6 geometry-only archive and the verified Panoptic recovery archive. Do not publish these until dataset redistribution permissions are checked.

## A. Run the actual live GPU demo (required for course live demonstration)

1. Create a fresh Kaggle notebook. Import `../notebooks/Live_Deployment_07.ipynb`.
2. Enable a GPU T4 and Internet. Add `../local_only/recovery/phase_06/MPI_Phase6_Recovery.tar.gz` as a private Kaggle dataset/input. If Kaggle extracts it automatically, the notebook accepts the `mpi_phase6_validation` folder as well. Do not attach the whole demo ZIP as input.
3. Run cells in order. Only eight preselected synchronized frames are decoded, one AVI at a time. If the official dataset download fails, acquire the authorized S1/Seq1 `vnect_cameras.zip` and attach it privately. The notebook looks for that exact filename. The source images remain in the temporary workspace, not the recovery archive.
4. The smoke-test cell runs the complete pipeline on an outlier frame. It verifies actual loader units, final coordinates, gradients, visible Gaussians and 500 iterations for both methods. It tries up to three predetermined frames if a frame fails. Do not claim a working live demo if this cell fails.
5. Launch Gradio. Choose a frame and condition, then click **Run full live comparison**. The click runs fresh MeTRAbs and both optimizations; no cached prediction is substituted. A case can worsen, improve or fail detection, and the app reports the actual outcome.
6. Kaggle local-port access can be restricted. If appropriate under your dataset license and institution policy, set `SHARE=True` in the launch cell to use a password-protected Gradio share tunnel. Share links are external and temporary; keep them private. If the tunnel is unavailable, use the notebook directly:

```python
preview, fig, details = run_live(fids[0], 'view_outlier_80px')
display(preview, fig)
print(details)
```

7. Run the final checkpoint cell and download `/kaggle/working/MPI_Phase7_Demo_Recovery.tar.gz` from Output. Save a notebook version with output. Keep the session running during live presentation, or restore its checkpoint into a fresh GPU session. A restored session still needs the CUDA environment and may need to reacquire videos/model. The archive intentionally excludes raw images, weights and the environment.

### Conditions

Normal; camera-specific per-joint outliers (25% probability per joint, 80px Gaussian perturbation to a selected camera); 6px Gaussian observation noise; synthetic image occlusion; 4x downsample/upsample. Same Phase 6 frozen thresholds and seed. Synthetic outliers are not a real whole-camera failure. Only eight frames are available for demo selection; demo results are not a new benchmark and must not be combined with the Phase 6 evidence.

## B. Launch laptop-friendly replay (Windows or Linux)

In the `deployment/` folder, use Python 3.10 to 3.13 with a fresh environment:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```

Linux/macOS: use `.venv/bin/python` instead. Open `http://127.0.0.1:7860`. The Panoptic tab compares actual saved DLT initialization with optimized SkelSplat; it is not the gated-method ablation. The Research results tab displays Phase 6 historical metrics. Once the live notebook has generated its own recovery:

```powershell
.venv\Scripts\python.exe app.py --mpi-archive "C:\path\to\MPI_Phase7_Demo_Recovery.tar.gz"
```

This enables the MPI comparison tab, using real final predictions from the demo archive. The local viewer does not require a GPU, video downloads, or any API key. First-time package installation needs Internet; replay itself does not.

## C. Presentation sequence

1. Show the historical research results: 17.112 mm Panoptic subset baseline; camera-outlier stress 43.057 → 32.977 mm, 23.41% reduction from 64 paired Phase 6 frames (rounded logs).
2. Show a normal live case, then a camera-outlier live case. Do not promise improvement for every frame. Show failed or negative examples honestly.
3. Rotate the 3D skeletons and explain the fixed reliability gate (max residual >40px and median >15px) and robust initialization. Point out the shared optimizer, rather than claiming an architectural change.
4. Use the offline replay only as a backup, explicitly labelled replay. The course live requirement is fulfilled only after successful real execution.

## D. Limitations and verification

The provided `MPI_Phase6_Recovery.tar.gz` contains config, geometry, selection and geometry audit only. `detections/`, `prepared/`, `logs/` and `runs/` are empty. It does not recover the original Phase 6 3D predictions. Historical metrics were recovered from rounded logs. No original Phase 6 benchmark rerun was performed.

Local checks: notebook schema and code compilation, worker syntax, numerical CPU triangulation using actual recovered geometry with synthetic projections, genuine saved Panoptic archive loading (290 poses), Plotly rendering and Gradio Blocks construction. CUDA/MeTRAbs runtime, dataset download, full live smoke test and Kaggle browser/tunnel availability remain unverified. Run the notebook before presenting. No fabricated metrics or skeletons are included.

Source: pinned SkelSplat commit `16ed180b99c47c565d27256370a8eb9a97f87ae6`; original repository https://github.com/laurabragagnolo/SkelSplat. MPI-INF-3DHP: https://vcai.mpi-inf.mpg.de/3dhp-dataset/. Keep recovered archives and any resulting pose artifacts private until authorized for redistribution.
