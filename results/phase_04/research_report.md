# SkelSplat Phase 3A–C and Phase 4

## Phase 3A: Optimization audit
Reported final MPJPE nearly equals starting-pose MPJPE. This DOES NOT prove a gradient bug, but requires verifying saved final joint coordinates or instrumented optimization before claiming SkelSplat improves triangulation.
Mean initial DLT: 18.533326 mm, reported final: 18.533323 mm

## Phase 3B/3C: Prespecified synthetic stress on real MeTRAbs detections (initialization-only)
|Condition|DLT MPJPE mm|Confidence MPJPE mm|Delta mm|Paired scenes|
|---|---:|---:|---:|---:|
|clean|18.533|18.583|-0.050|199|
|gaussian_6px|25.760|25.814|-0.054|199|
|view_outlier_80px|42.113|21.970|+20.143|199|
|view_dropout_25pct|19.021|19.072|-0.050|199|

## Phase 4: SkelSplat GPU paired comparisons
|Condition|Baseline mm|Candidate mm|Delta mm|Pairs|95% CI delta mm|
|---|---:|---:|---:|---:|---|
|clean_skelsplat|18.533|18.583|-0.050|199|[-0.150, +0.000]|
|gaussian_6px_skelsplat|27.881|27.881|+0.000|16|[+0.000, +0.000]|
|view_outlier_80px_skelsplat|47.073|23.169|+23.904|16|[+18.454, +30.075]|

Full Phase 4 GPU completion: **True**

The stress sets are synthetic and pre-registered by seed. No scenes selectively omitted; threshold tuning occurred on development data. Camera/dropout stress applies to geometric initialization, not SkelSplat GPU scenes.

## Limitations
- S1/Seq1 199 frames only
- synthetic stress injected into real MeTRAbs detections
- method is an initialization ablation, not a novel end-to-end Gaussian optimization loss
- optimizer changes from initial coordinates require separate position-level verification
