# GDN engineering and algorithm benchmarks

**OC Labs · 12 December 2026 · Brisbane**

Our new **GDN-A01 V20.10-C3** research candidate used **24.94% less CPU time than C2** to rank pixels and return a complete top-100 table. A second run on the same machine saved **27.71%**. C3 improved on all five inputs in both runs. We checked the last output of every timed batch against an exhaustive reference. All **5,400** comparisons matched.

For a separate software repair, GPT-6.3 Astra at Extra High produced a one-file change for python-tabulate. The original failed 18 alignment checks. The patched version passed all 26. **[Apply the patch and run the tests yourself](repair/)** using the pinned upstream revision.

## Algorithmic optimisation

[<img src="GDN-Results-12-Dec-2026.png" width="520" alt="GDN-A01 C3 used less CPU than C2 on all five RGB inputs. CPU reduction ranged from 6.23% to 30.77% in the first run.">](GDN-Results-12-Dec-2026.png)

Each input contains 273,280 RGB rows. We start with decoded data and finish with the selected table and sum, including original row positions and stable tie handling. Times below are the sums of five per-input medians, with equal weight for each input.

| Warm RGB ranking | Run 1 | Run 2 |
|---|---:|---:|
| Previous C2 CPU time | 2.3762 ms | 2.2673 ms |
| New C3 CPU time | 1.7835 ms | 1.6392 ms |
| **CPU reduction vs C2** | **24.94%** | **27.71%** |
| Elapsed time reduction vs C2 | 25.57% | 27.70% |
| CPU reduction vs NumPy partition with stable ties | 87.55% | 88.40% |
| CPU reduction vs pandas nlargest | 96.98% | 97.14% |

C3 cleared the 5% improvement target against C2 in both runs. The smallest gain in the first run was 6.23% on data with many tied scores. Both runs used the same shared Linux host with a single logical CPU assigned to this process. The comparison covers 16,200 timed calls across six methods in three-call batches. Each method received the same warm-up treatment. The native build passed 29 post-build tests.

[Read the method](c3/) · [First sample set](c3/samples.csv) · [Repeat sample set](c3/repeat/samples.csv) · [Recreate all five inputs and check the 500 selected rows](reference/)

## Computational optimisation in GDN

### Replaying a fixed repair

The scripted task requires a final incomplete batch to survive processing and invalid sizes to be rejected. Each run first proposed an incomplete fix that passed the executable checks. The scripted reviewer caught a boolean-input regression. Every normal run accepted the corrected candidate with the same digest. Q04 also checked the handoff to a separate working copy.

| Configuration | Mean CPU | CPU reduction vs RC11 | Mean elapsed | Elapsed reduction |
|---|---:|---:|---:|---:|
| RC11 baseline | 1.9651 s | — | 2.0154 s | — |
| H07 | 0.9161 s | **53.38%** | 1.4033 s | 30.37% |
| Q04 including handoff | 0.9896 s | **49.64%** | 1.4663 s | 27.24% |

All 18 normal replays passed. Three additional uncertainty controls blocked as expected. The six observations per configuration ran in three forward/reverse blocks on Linux with system Python 3.13.5. The measurements count process and child CPU, excluding extraction and outer setup. The internal 80% CPU target remains open. [Recorded observations](engineering.csv) · [Measurement details](measurement.json)

### Repeated verification on three focused fixtures

The engineering team ran **52 scripted jobs across three fixtures** derived from Gazebo Math, canmatrix and python-can. All 52 passed, including 208 engine checks and 104 recipient checks. The system refused 104 deliberate attempts to use altered evidence or overwrite existing output.

- **Compiler setup matters.** Precompiling fixed third-party headers reduced CPU time by 19.35% on average once prepared. Across the two measured Gazebo jobs, including preparation, the saving was 5.55%. A single average job would cost about 8.25% more CPU with preparation included. This pilot used two pairs.
- **Startup savings varied.** Across the three case means, the alternative recipient startup setting used 2.12% less CPU in the first series and 5.13% less in the repeat. Two Python fixtures used more total CPU in the repeat. A concurrent header build affected the first series’ elapsed measurements.

[Read the Q04 methods and limitations](q04/q04-method.md) · [Inspect all 52 jobs](q04/q04-runs.csv)

## Check the results

From this directory, use Python 3.12. The following scripts use the standard library. They validate the measurement records and recalculate the comparisons.

```sh
python3 c3/verify.py
python3 c3/verify.py --repeat
python3 q04/verify_q04.py
python3 verify.py
```

The last command covers the fixed repair and an earlier [C2-only comparison with five alternatives](a01-c2.csv). In that earlier comparison C2 saved 3.40% against C1, below the 5% target, and used 0.58% more CPU than original V20.10. A short-interval process clock initially returned zero medians. We reran every method with the same user-plus-system CPU clock. The earlier CSV records three-call batch totals in nanoseconds. Its order digits 1–6 follow the method columns from left to right. Each method has 90 batches per input. The C3 runs compare both versions again within each run.

OC Labs used GPT-6.3 Astra for engineering and verification work. These internal results measure local software on specific workloads. A matched comparison of Astra generations, AI inference costs, financial savings and external replication remain open. The public materials let readers reproduce the repair, generate reference outputs and audit the timing arithmetic. Repeating the private implementation timings requires the research builds.

[Free GDN Phase One developer preview](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone) · [Share independent evaluation feedback](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1)
