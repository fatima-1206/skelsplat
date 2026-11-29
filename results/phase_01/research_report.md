# SkelSplat Panoptic baseline reproduction attempt

Published Table 3 reference: 20.9 mm (4 cameras).
Our final measured MPJPE: 17.112 mm
Optimizer audit passed: True
Completed selected evaluation: True

|Sequence|Attempted|Four-view valid|Optimized|Initial mm|Final mm|
|---|---:|---:|---:|---:|---:|
|171204_pose5|150|146|146|18.32091576225262|16.8383540214224|
|171204_pose6|150|144|144|18.65777450289553|17.389398954116572|

Local COCO19 Panoptic reproduction attempt; exact authors detector checkpoint, selection and protocol not confirmed. Repository defaults may differ from paper settings.
No direct Panoptic-to-MPI degradation claim: native joint sets and protocol differ. Final MPJPE independently calculated from saved post-update Gaussian centers.
Original default loss retained; only instrumentation, output settings and selected scene indices differ.

See optimizer_audit.json, instrumentation.diff, detector_provenance.json, per-scene NPZs and logs.
