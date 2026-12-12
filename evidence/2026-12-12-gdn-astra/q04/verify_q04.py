"""Verify the published ledger's internal consistency and recompute results with Python 3."""
from csv import DictReader
from json import loads
from math import isfinite
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest_format(value):
    return len(value) == 64 and all(c in '0123456789abcdef' for c in value)


def measurements():
    identities = loads((ROOT / "q04-identity.json").read_text())
    with (ROOT / "q04-runs.csv").open(newline="") as file:
        records = list(DictReader(file))
    require(len(records) == 52, "Expected two 24-run startup series and four header runs")
    require(len({r["summary_sha256"] for r in records}) == len(records), "Repeated summary digest")
    series = {
        "startup_first": (["Q04-FAST", "Q04-RECIPIENT-FAST"],
                          {"07-canmatrix": 5, "09-pcan": 5, "01-gazebo": 2}),
        "headers": (["ordinary", "precompiled"], {"01-gazebo": 2}),
        "startup_repeat": (["Q04-FAST", "Q04-RECIPIENT-FAST"],
                           {"07-canmatrix": 5, "09-pcan": 5, "01-gazebo": 2}),
    }
    expected_order = []
    for name, (settings, counts) in series.items():
        for case, pairs in counts.items():
            for pair in range(1, pairs + 1):
                order = settings if pair % 2 else list(reversed(settings))
                expected_order.extend((name, case, str(pair), arm) for arm in order)
    for row, expected in zip(records, expected_order):
        key = tuple(row[k] for k in ["series", "case", "pair", "setting"])
        require(key == expected, f"Order mismatch {key} vs {expected}")
        fixture = identities["fixtures"][row["case"]]
        require(row["candidate_sha256"] == fixture["candidate_sha256"], f"Candidate mismatch {key}")
        require(int(row["request_bytes"]) == fixture["request_bytes"], f"Request size mismatch {key}")
        for field in ["evidence_sha256", "review_sha256", "summary_sha256", "candidate_sha256"]:
            require(digest_format(row[field]), f"Digest format {key}")
        require(row["integration"] == "PASS", f"Integration failure {key}")
        for field, count in [("receipt_count", 4), ("engine_checks", 4),
                             ("recipient_checks", 2), ("refused_controls", 2)]:
            require(int(row[field]) == count, f"Invalid {field} at {key}")
        for metric in ["cpu_s", "wall_s", "recipient_cpu_s", "recipient_wall_s"]:
            require(isfinite(float(row[metric])) and float(row[metric]) > 0, f"Invalid timing {key}")
    print(f"Verified {len(records)} ledger entries")
    return records, series


def compare(control, trial):
    reduction = 100 * (control - trial) / control
    return f"{control:.6f} -> {trial:.6f} seconds, reduction {reduction:.2f}%"


def main():
    rows, series = measurements()
    build = loads((ROOT / "q04-build.json").read_text())
    require(abs(sum(build[k] for k in ["compiler_cpu_s", "wrapper_cpu_s", "outer_cpu_s"])
                - build["build_cpu_s"]) < 1e-8, "Inconsistent CPU setup record")
    for name, (settings, counts) in series.items():
        print(name)
        for metric in ["cpu_s", "wall_s", "recipient_cpu_s"]:
            total = [0.0, 0.0]
            for case in counts:
                times = [mean(float(r[metric]) for r in rows
                              if (r["series"], r["case"], r["setting"]) == (name, case, setting))
                         for setting in settings]
                print(f"  {case} {metric} {compare(*times)}")
                total = [x + y for x, y in zip(total, times)]
            if name != "headers":
                print(f"  Sum of case means {metric} {compare(*total)}")
            elif metric in ("cpu_s", "wall_s"):
                cost = build["build_" + metric]
                print("  Two jobs with setup", compare(2 * total[0], 2 * total[1] + cost))
                print("  One mean job with setup, estimate", compare(total[0], total[1] + cost))
    print("The ledger supports arithmetic checks. Execution requires the original private packages.")


if __name__ == "__main__":
    main()
