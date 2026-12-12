"""Recompute the two CPU comparisons from the published samples using Python 3.10+."""

import csv
import itertools
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise SystemExit("FAIL " + message)


def load_csv(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def reduction(candidate, reference):
    return 100 * (1 - candidate / reference)


def engineering(metadata):
    rows = load_csv("engineering.csv")
    arms = ["RC11", "H07", "Q04"]
    order = (arms + arms[::-1]) * 3
    require([r["arm"] for r in rows] == order + arms, "unexpected engineering sequence")
    for i, row in enumerate(rows, 1):
        require(int(row["sequence"]) == i and row["valid"] == "True", f"run {i}")
        require(row["exit_code"] == "0" and row["publication_authorized"] == "False", f"exit {i}")
        for key in ("cpu_s", "wall_s"):
            value = float(row[key])
            require(math.isfinite(value) and value > 0, f"duration {i}")
        if i > len(order):
            require(row["mode"] == "uncertain" and row["status"] == "BLOCKED"
                    and row["reviews"] == "NEEDS_REVIEW", f"uncertainty {i}")
            continue
        require(row["mode"] == "normal" and int(row["block"]) == (i - 1) // 6 + 1, f"block {i}")
        require(row["status"] == "CHECKS_PASSED" and row["reviews"] == "REJECT / ACCEPT"
                and row["check_counts"] == "2 / 2", f"reviews {i}")
        require(row["candidate_sha256"] == metadata["candidate_sha256"], f"candidate {i}")
        if row["arm"] == "Q04":
            require(row["integration"] == "PASS", f"integration {i}")
    print("RBS-001   18 normal passes, 6 handoffs, 3 uncertainty blocks")
    for key in ("cpu_s", "wall_s"):
        avg = {arm: mean(float(r[key]) for r in rows[:18] if r["arm"] == arm) for arm in arms}
        for arm in arms:
            delta = reduction(avg[arm], avg["RC11"])
            print(f"{arm:5} {key:7} {avg[arm]:.6f} s    reduction vs RC11 {delta:7.2f}%")


def algorithm(metadata):
    rows = load_csv("a01-c2.csv")
    workloads = ("china", "flower", "random", "ties", "all_equal")
    keys = [(r["workload"], int(r["trial"]), int(r["block"])) for r in rows]
    design = list(itertools.product(workloads, range(1, 4), range(1, 31)))
    require(sorted(keys) == sorted(design), "missing or duplicated blocks")
    arms = metadata["methods_in_header_order"]
    require(len(arms) == len(set(arms)) == 6, "method count")
    require(metadata["calls_per_block"] == 3, "batch size")
    for row in rows:
        require(sorted(row["order"]) == list("123456"), "execution order")
        for arm in arms:
            for clock in ("cpu_ns", "wall_ns"):
                require(int(row[arm + "_" + clock]) > 0, "nonpositive time")

    for workload in workloads:
        for trial in range(1, 4):
            orders = [r["order"] for r in rows if r["workload"] == workload and int(r["trial"]) == trial]
            for position in range(6):
                require(set(Counter(order[position] for order in orders).values()) == {5}, "order balance")
    print("A01 C2   450 blocks, 2700 three-call batches")
    for clock in ("cpu_ns", "wall_ns"):
        total = dict.fromkeys(arms, 0.0)
        for workload in workloads:
            sample = [row for row in rows if row["workload"] == workload]
            times = {arm: median(int(r[arm + "_" + clock]) / 3 for r in sample) for arm in arms}
            for arm, duration in times.items():
                total[arm] += duration
            if clock == "cpu_ns":
                print(f'{workload:10} C2 vs pandas {reduction(times["c2_native_table"], times["pandas_nlargest"]):.2f}%')
        for arm, value in total.items():
            delta = reduction(total["c2_native_table"], value)
            print(f"{arm:29} {clock:8} {value / 1e6:10.6f} ms    C2 reduction {delta:7.2f}%")
        if clock == "cpu_ns":
            passed = reduction(total["c2_native_table"], total["frozen_c1"]) >= 5
            print("5% C1 improvement target", "met" if passed else "missed")


if __name__ == "__main__":
    record = json.loads((ROOT / "measurement.json").read_text(encoding="utf-8"))
    engineering(record["engineering"])
    algorithm(record["a01_c2"])
