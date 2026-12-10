# GDN engineering verification evidence — OC Labs

## Your tools. Your choice.

GDN offers an additional, free and open-source verification option for AI-assisted development. You do not need to abandon your existing tools to evaluate it. Our aim is measurable improvement against defined internal baselines while preserving verification quality and human authority. We do not claim computational superiority over competing products without reproducible comparative evidence. External model providers may charge separately.

## GDN-A01 V20.7 research update — 9 December 2026

**85.18% lower median process CPU time (6.75× speedup)** compared with pandas nlargest on a controlled top-100 selection workload over 273,280 image-derived rows. The array-first route used the existing V20.6 native kernel. The calibration recorded 270 correct measured output batches, 162 Python oracle cases, nine invalid-input rejections and two negative-control rejections.

| Comparator / route | Median CPU time |
| --- | ---: |
| pandas nlargest | 7.155 ms |
| Partition array comparator | 3.452 ms |
| V20.6 existing | 2.024 ms |
| V20.7 DataFrame | 1.550 ms |
| V20.7 array-first auto | 1.061 ms |

[Read the dated calibration report, environment and limitations](evidence/2026-12-09-gdn-a01-v20.7-calibration.md).

These are internal single-host, workload-specific measurements, not independent validation, a general compute-saving guarantee or measured financial savings. The proprietary research implementation remains separate from the free GDN Phase One developer preview.

## Hybrid V1 research update — 5 December 2026

Our offline folder-guided hybrid prototype reduced serialized request data by **59.35% across 15 synthetic workloads**, reaching **59.44%** on the hard workload group. Local prototype CPU time fell **44.49%** overall; all 93 fixed-candidate fixture checks passed. The prototype retains separate creator/verifier routing and a human publication gate in its design.

These results compare against a simplified mock controller, not the released GDN engine or live AI inference. They do not establish total AI computational, financial, or end-to-end time savings. The 50% validated computational savings target remains open.

### Illustrative future cost savings

GDN Phase One remains free and open source. If future real-model testing establishes equivalent reductions in **billable computational cost**, at the observed hard-workload payload reduction of 59.44%, a comparable $1,000 computational workload would cost $405.60, representing $594.40 in potential savings. At the combined payload reduction of 59.35%, the analogous illustrative saving would be $593.50 per $1,000. These are conditional scenarios at unchanged workload and pricing, not measured savings, forecasts or guarantees. Request bytes do not directly determine inference costs; provider usage, output tokens, caching, verification and retries must also be measured. External provider charges may apply even though GDN is free.

[Read the benchmark results, methodology and limitations](https://github.com/timothyanderson096-ocdealcheck/gdn-engineering-benchmarks/blob/main/evidence/2026-12-05-hybrid-v1-prototype.md).

## Free standalone GDN developer preview

The separately released [GDN Phase One developer preview](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone) is available under Apache-2.0. Download the named source ZIP or Python wheel from its [release page](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc11), read its security requirements, and optionally share [independent evaluation feedback](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/issues/1).

The historical experiments below concern the GDN method and earlier implementation work, not independent validation of the standalone release. The developer preview is not for production use and is not a security sandbox.


Public engineering verification evidence from **[OC Labs](https://oc-labs.com.au/)**.

[50 public pull requests across 26 external repositories in one Brisbane day](evidence/2026-11-18-brisbane-pr-benchmark.md) · Inspect the fixes, daily-volume comparison, and all 50 pull requests.

[See a merged fix in practice: Windows tab completion in cmd2](evidence/case-study/cmd2-windows-path-completion.md).

GDN is an evidence-driven verification approach for AI-assisted software engineering. It separates creation from independent verification so that a plausible repair is not accepted merely because it looks correct or passes the most obvious checks.

Across two controlled three-case Node.js/TypeScript rounds and one single-case third round, **GDN achieved 6 verified repairs out of 7, compared with 3 out of 7 for a matched single-agent baseline**. The comparison produced three GDN wins, four ties, and zero GDN losses. One tie was a mutual failure: verification correctly withheld acceptance, but the bounded repair loop did not produce a verified result.

The key difference is not “more agents.” It is independent, evidence-driven verification of whether an apparent repair satisfies the relevant boundary conditions. In all three GDN wins, verifier-executed evidence exposed failures after the initial repair and normal checks had appeared to pass.

All seven cases—including ties and the mutual failure—are available here with protocols, pinned commits, frozen task statements, acceptance controls, control hashes, blinded review records, patches, commands, and limitations.

## Verified upstream contributions

### Consolidated engineering portfolio — 10 December 2026

The connected-account portfolio across Timothy Anderson, Spotted Ridge Engineering, OCDealCheck, OC Labs and GDN records **198 pull requests across 84 repositories, including 73 merges (65 external)**.

| Scope | PRs | Merged | Open | Closed without merge | Repositories |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| External | 177 | 65 | 85 | 27 | 78 |
| Owned / fork | 21 | 8 | 4 | 9 | 6 |
| **Total** | **198** | **73** | **89** | **36** | **84** |

[Inspect the dated aggregate snapshot and reconciliation method](evidence/portfolio-snapshot-2026-12-10.json). This is a historical, account-wide engineering record, not a GDN-only benchmark or a claim that all contributions used GDN. It includes work other than bug fixes; external merges do not imply endorsement or a commercial relationship. The connected account may see records unavailable to a public search. The earlier November snapshot is retained below.


**[See the accepted-engineering portfolio: major merged fixes in PX4, cantools, GPSDrivers and Micopay](evidence/UPSTREAM-CONTRIBUTIONS.md).** Each case links directly to the upstream pull request and names its tests, limitations and verified merge date. BYD work awaiting maintainer decisions is shown separately rather than counted as accepted.

Historical accepted updates, checked 3 November 2026: **Home Assistant's daylight-saving scheduling correction** and **pynmea2 recovery and additional verification**, preserving Erfouni's original repair credit. The [dated portfolio snapshot](evidence/portfolio-snapshot-2026-11-03.json) records 104 external PRs across 49 repositories, including 33 merged; the detailed portfolio separates repairs, documentation, recovery work and pending contributions.

## Current highlights and ongoing work

### Flagship external reference — Micopay PR #34

[Read the case study: database schema drift and the accepted verification patch](evidence/case-study/micopay-schema-parity.md).

A GDN-style verification contribution to [Micopay/micopaybridge PR #34](https://github.com/Micopay/micopaybridge/pull/34) was merged after the maintainer explicitly selected it over a competing implementation on the same issue.

The accepted approach did more than patch the visible mismatch:

- it challenged the lower-risk architectural option instead of assuming the more obvious ownership change was safe;
- it identified that changing schema ownership without also changing startup sequencing could break clean-database startup;
- its parity test exposed a real runtime/migration divergence: `min_rate` was `DECIMAL(5,4)` at runtime versus `DECIMAL(10,6)` in the migration;
- a mutation check restored the old type and confirmed that the targeted parity assertion failed;
- the resulting guard runs offline from source definitions, so future schema drift can fail CI without requiring PostgreSQL.

The maintainer specifically cited the architectural reasoning, the real defect found by the parity test, and the mutation check as reasons this PR was chosen. This is currently the strongest third-party public reference for the verification-first engineering approach.

### Ongoing external verification work

Additional public engineering contributions are being used to test the same workflow across different repositories and problem classes: inspect the requirement, challenge the apparent fix, build an executable assertion, attempt to falsify the repair, and only then classify the result.

Work in progress is **not counted as evidence** in the headline benchmark. Only results that are independently reviewable, merged, or otherwise externally validated will be promoted into the evidence set.

### Internal hardening / dogfooding

The same verification discipline is also being applied internally to OC Labs software: extracting decision logic into directly testable services, adding invariant and boundary tests, enforcing fail-closed validator contracts, removing duplicated or dead code, and keeping unverified changes off production paths.

This internal work is treated as engineering hardening rather than external proof. Its purpose is to make the method stricter on our own software before making broader claims about it elsewhere.

## Results

| Round and case | Single-agent baseline | GDN | Comparative result |
| --- | --- | --- | --- |
| Round 1: query-string encoded separators | Fail | Pass | GDN win |
| Round 1: p-map mapper indices | Pass | Pass | Tie |
| Round 1: validator.js malformed dates | Pass | Pass | Tie |
| Round 2: camelcase numeric boundary | Fail | Fail | Mutual-failure tie |
| Round 2: cli-truncate marker width | Fail | Pass | GDN win |
| Round 2: Commander uppercase exponent | Pass | Pass | Tie |
| Round 3: ofetch generic `create()` propagation | Fail | Pass | GDN win |
| **Combined verified repairs** | **3 / 7** | **6 / 7** | **3 wins, 4 ties, 0 losses** |

“Verified repair” means the arm satisfied the stated invariant, frozen acceptance control, repository regression checks, and scope discipline. A green direct example was insufficient when executed boundary evidence contradicted the requirement.

## Inspect the evidence

- [Round 1 evidence](evidence/round-1/README.md) — GDN 3/3, baseline 2/3.
- [Round 2 evidence](evidence/round-2/README.md) — GDN 2/3, baseline 1/3.
- [Round 3 evidence](evidence/round-3/README.md) — single-case GDN win; GDN 1/1, baseline 0/1.
- [Flagship verified-repair case study](evidence/case-study/verified-repair.md).
- [Reproducibility guide](REPRODUCIBILITY.md).
- [Public-release scope and exclusions](PUBLIC-RELEASE.md).
- [Third-party notices](THIRD-PARTY-NOTICES.md).
- [Local Creator–Verifier evidence demo](demo/creator-verifier/README.md).

The repository also contains the broader deterministic GDN implementation and its existing verification architecture. See [provider and trusted-verifier architecture](PROVIDER_AUTOMATION.md) for that separate implementation surface.

## Run the existing repository checks

```sh
npm ci
npm run check
```

The public baseline registers externally controlled trusted-verifier integration tests as skipped when their separate control pack is unavailable. The three-round evidence release does not reconstruct or replace those controls.

## Run the evidence demo

The Creator–Verifier demo is a dependency-free local explanation of Round 1 Case 1, not a production product:

```sh
cd demo/creator-verifier
npm ci
npm test
npm run dev
```

It contains no analytics, tracking, credentials, external services, or publishing configuration.

## Limitations

- Seven small public utility-library defects are not representative of all software engineering; Round 3 contains only one case.
- All sessions used the same inherited model family; the experiment tests role and session separation, not model-family independence.
- The coordinator prepared controls and made the final evidence classification; there was no external human adjudicator.
- GDN added verification cost in all cases, while only three cases produced a different successful source outcome.
- One Round 2 case remained a failure after the permitted GDN repair loop. Detection did not guarantee repair.
- Exact active-agent time, serving model identifier, reasoning effort, token usage, and credit cost were unavailable.
- This is not production certification, security certification, or proof of universal superiority.

## Research collaboration with OC Labs

OC Labs welcomes independent evaluation of its computational and algorithmic optimisation research, including reproducibility and correctness testing under agreed scope.

- [OC Labs website](https://oc-labs.com.au/).
- [Research enquiries](mailto:tim@oc-labs.com.au).

Do not post credentials or private customer data in public issues.

These public records document specific engineering work and controlled experiments. Their stated scope and limitations apply; open-source contributions do not imply a customer relationship or endorsement.

## Accurate public finding

> Across seven controlled Node.js/TypeScript cases, GDN achieved 6 verified repairs compared with 3 for matched single-agent baselines. The result included three GDN wins, four ties, and zero GDN losses. The wins occurred when independent verification exposed failures after the initial repairs and normal checks had appeared to pass.

For Round 3 specifically:

> In this single case, both initial engineers produced the same incorrect abstraction, but independent GDN verification detected it and the permitted bounded repair produced the only acceptance-passing patch.

These findings are scoped to the published seven-case evidence set. The Round 3 result supports a single-case conclusion only.
