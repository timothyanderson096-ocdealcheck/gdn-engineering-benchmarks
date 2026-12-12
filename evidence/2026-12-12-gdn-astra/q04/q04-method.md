# GDN Q04 engineering replay · 12 December 2026

OC Labs measured CPU and elapsed time for applying and checking known repairs on three focused excerpts. Scripted workers supplied the same patch in every repeat of a case. A baseline check reproduced the expected defect, a scope check confirmed the permitted change, and the corrected candidate passed both checks. Q04 then verified the records, integrated into a fresh copy, and ran both recipient checks. We also tried a false evidence digest and an overwrite. Both had to be refused.

## A compiler change for repeated binding checks

We tested precompiling the fixed third-party pybind11 header with GCC on the Gazebo binding fixture. The experiment used two matched pairs in ordinary, precompiled, precompiled, ordinary order. Both settings used Q04-RECIPIENT-FAST. Each job still compiled and tested the original, corrected and freshly integrated C++ sources. The same nine binding checks ran in each build. We cached third-party header processing only.

| Local scope | Ordinary | Precompiled | Reduction |
|---|---:|---:|---:|
| Mean CPU seconds per job with the header prepared | 13.8116 | 11.1385 | 19.35% |
| Mean elapsed seconds per job with the header prepared | 14.1004 | 11.4279 | 18.95% |
| Two jobs, CPU seconds including one header build | 27.6233 | 26.0897 | 5.55% |
| Two jobs, elapsed seconds including one header build | 28.2008 | 26.7273 | 5.23% |

The two-job totals add separately measured setup to the two cached runs. Preparing and checking the roughly 100 MB header cost 3.8127 CPU seconds and 3.8715 elapsed seconds. Applying that cost to one mean job would raise CPU use by 8.25%. Both pairs showed a warm reduction. Two pairs on one shared host give preliminary evidence.

The setup used C++17 with GCC 14.2.0, shared position-independent output at optimisation level zero, the local Python headers and pybind11 2.13.6. We built a fresh header for this compiler, toolchain, flags and include tree, then mounted it read-only. A separate compiler trace confirmed header reuse. Preparation time covers header copying, the build and digest checks. The diagnostic trace is outside the timing. We collected compiler CPU inside the isolated build and added wrapper and host preparation CPU. See `q04-build.json`.

## Recipient startup

We compared Q04-FAST with Q04-RECIPIENT-FAST on [Gazebo Math #834](https://github.com/gazebosim/gz-math/pull/834), [canmatrix #949](https://github.com/ebroecker/canmatrix/pull/949) and [python-can #2119](https://github.com/hardbyte/python-can/pull/2119). Gazebo uses a minimal binding fixture with test doubles. The two Python fixtures cover SYM type labels and PCAN timestamp handling. The cases represent focused excerpts of those historical fixes.

The only treatment in these two series is interpreter startup for approved, digest-checked, standalone recipient checks. H07 and its settings are fixed. Each case starts with control then treatment, reversing order in the next pair. Each series has two pairs for Gazebo and five pairs for each Python fixture. First compute each case mean per setting, then sum those means to count each case once. The compiler change above is a separate experiment.

The first series overlapped an exploratory header build during Gazebo. Shared CPU contention affected elapsed times. The complete second series ran after the header experiment ended. Both series are in the ledger, with every timed comparison retained. Two earlier setup attempts stopped before any worker job completed, one on a read-only mount path and one on executable permissions missing after archive extraction. We repaired the setup and restarted from clean output directories.

| Three-case aggregate | First series | Full repeat |
|---|---:|---:|
| CPU seconds, control → treatment | 13.8864 → 13.5927 | 15.0988 → 14.3246 |
| CPU reduction | 2.12% | 5.13% |
| Elapsed time reduction | −18.68% with overlap | 4.50% |
| Recipient retest CPU reduction | −1.22% | 4.61% |

Gazebo dominates these totals. In the repeat its total CPU fell 5.95%, while the canmatrix and PCAN workflows used 3.66% and 6.34% more CPU. The isolated recipient cost varied between series, so the full-job differences cannot be assigned confidently to the change in interpreter startup alone.

Across both startup series and the compiler experiment, 52 of 52 timed jobs passed. The ledger covers 208 engine checks, 104 fresh recipient checks and 104 refused negative controls. The 52 jobs repeat three fixtures.

## Audit the numbers

Run `python3 verify_q04.py` in this directory. The script checks the ledger against case identities, check counts and order and reports reductions computed as 100 × (1 − trial / control). Negative values indicate higher consumption. The rows include SHA-256 digests of each private run summary, evidence tree and delivery review. The public files support verification of the arithmetic and cross-checks of the reported records. The original private packages are required for execution.

The timed interval begins at preparation of the repair plan and ends after the two refusal controls. It includes the local workflow, integration and recipient checks. CPU is the sum of process time and user plus system time for reaped children. Elapsed time uses the monotonic clock. The runner excludes outer sandbox setup, extraction and writing its final summary. The host ran Linux x86-64 on an Intel Xeon Platinum 8573C with the jobs pinned to logical CPU 3 and Python 3.12.16. Other activity on the shared host can affect both timing measures. The measurements cover local scripted checks. They give no estimate for live AI inference, full-repository repair, model-to-model improvement, billable savings or upstream acceptance.
