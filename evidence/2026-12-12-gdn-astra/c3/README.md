# GDN-A01 | RGB table benchmark, 12 December 2026

The V20.10-C3 research candidate used **24.94% less process CPU** and **25.57% less elapsed time** than V20.10-C2 in a warm, five-input comparison on one Linux host. For CPU, the sum of the five per-call medians fell from 2.3762 ms to 1.7835 ms. All five inputs improved. Analysing each of the three trial groups separately gives 24.16%, 21.76% and 27.54% CPU reduction against C2.

| Input | C2 CPU µs | C3 CPU µs | CPU reduction |
|---|---:|---:|---:|
| China photo | 522.0 | 372.0 | 28.74% |
| Flower photo | 488.3 | 344.3 | 29.49% |
| Random RGB | 511.8 | 354.3 | 30.77% |
| Four levels per channel | 449.7 | 421.7 | 6.23% |
| All pixels equal | 404.3 | 291.2 | 27.99% |

Under the same equal-call calculation, C3 used 27.04% less CPU than the original V20.10, 30.47% less than C1, 87.55% less than the NumPy partition implementation and 96.98% less than the pandas nlargest implementation. All five predetermined CPU criteria passed. Results apply to these implementations and this host.

## What was timed

Each call takes a decoded array of 273,280 RGB pixels and returns a fresh pandas table of the 100 highest scores, original row indices, three colour channels and the final pandas score sum. Equal scores preserve input order. Every method scores the same inputs, with binary64 arithmetic. Installation, loading, decoding and compilation are outside the timer.

The host ran Linux on Intel Xeon Platinum 8573C with one logical CPU pinned and one process thread. The six methods ran in counterbalanced order, with eight initial warmups per method and one same-method untimed call before each batch. Three trials of 30 blocks covered each input. Each block contains six three-call batches. The timer used process user plus system CPU and a monotonic elapsed clock. Every batch is included. This measures warm local image ranking. GPU execution, model inference, billing and real-world throughput need separate measurements.

The full output from the last call in each of the 2,700 batches matched exhaustive scoring and stable sorting, including binary64 score bits and sum. An additional scalar reference matched all 500 selected rows and five sums on fresh C3 calls. All 29 post-build tests passed. The native implementation passed the normal and sanitised boundary suites. The probe for a deliberately incorrect boundary failed as intended.

## Check the arithmetic

Run `python3 verify.py` with Python 3.12 from this directory. The standard-library script checks the batch counts and counterbalancing, recalculates each median and reduction, and compares the result and sample checksum with `summary.json`.

Each `samples.csv` row holds one block. The `order` column uses digits 0 through 5 for V20.10, C1, C2, C3, pandas and NumPy respectively. Retain leading zeroes. Values are three-call batch totals in process CPU microseconds and elapsed nanoseconds. Divide by three for per-call times. For each method, sum the five input medians. Reduction equals 100 × (1 − C3 sum / comparator sum). The per-trial figures use the same formula restricted to each trial.

The implementation remains private. The data support public checks of the timing arithmetic and output fingerprints. Rerunning the candidate requires access to its source and compatible hardware. Machine details, validation counts, hashes and the separate scalar comparison appear in `verification.json`.

## Same-host repeat

A second invocation used an identical copy of the frozen benchmark and candidate, each on the same assigned logical CPU. The input hashes, result hashes, software, build hashes and procedure matched. CPU time fell from 2.2673 ms for C2 to 1.6392 ms for C3 across the five medians, **27.71% lower**. Elapsed time fell **27.70%**. All five workloads improved, and the second set of 2,700 checked batch outputs matched. These are two runs on one shared machine. The first remains the primary result.

Run `python3 verify.py --repeat` for the [repeat measurements](repeat/samples.csv). The [input and output digests](repeat/identity.json) cover the second timing pass. The separate [public reference](../reference/) uses a row-by-row digest encoding. The timed output digest uses column order followed by the sum. Compare digests within the same encoding.
