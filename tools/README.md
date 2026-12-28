# Engineering tools

Each project runs with Python 3.10+ and the standard library. Open a project for its example input, expected output and tests.

## Signals and timing

- [epoch-lock](https://github.com/DhruvL08/epoch-lock) — Align noisy event markers and average baseline-corrected signal windows.
- [spectral-scout](https://github.com/DhruvL08/spectral-scout) — Find dominant frequencies in short sensor recordings.
- [sample-clock](https://github.com/DhruvL08/sample-clock) — Audit sensor timestamps for dropped samples and clock jitter.

## Imaging and mechanics

- [mask-atlas](https://github.com/DhruvL08/mask-atlas) — Measure connected regions in binary image masks.
- [slice-compass](https://github.com/DhruvL08/slice-compass) — Map voxel coordinates into world space and back.
- [mesh-sentry](https://github.com/DhruvL08/mesh-sentry) — Check triangle meshes for holes and inconsistent winding.
- [beam-trace](https://github.com/DhruvL08/beam-trace) — Calculate deflection along a cantilever under multiple point loads.
- [reach-plane](https://github.com/DhruvL08/reach-plane) — Solve both elbow configurations of a planar two-link arm.

## Machine learning and statistics

- [fold-guard](https://github.com/DhruvL08/fold-guard) — Detect subject leakage between machine learning splits.
- [threshold-sweep](./threshold-sweep/) — Compare binary decision thresholds under asymmetric error costs.
- [paired-resample](./paired-resample/) — Estimate paired effects with a reproducible bootstrap.
- [transcript-diff](./transcript-diff/) — Trace word errors in speech recognition transcripts.

## Software systems

- [frame-budget](./frame-budget/) — Measure rendering stalls from frame presentation timestamps.
- [queue-lens](./queue-lens/) — Replay arrivals through a pool of parallel workers.
- [build-path](./build-path/) — Find the critical path through a dependency graph.
