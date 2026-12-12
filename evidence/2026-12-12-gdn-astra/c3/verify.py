"""Recalculate OC Labs warm RGB results using the Python standard library."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import hashlib
import json
import statistics
import argparse

ROOT = Path(__file__).resolve().parent
ARMS = ('V20.10', 'C1', 'C2', 'C3', 'pandas', 'NumPy')
CASES = ('china', 'flower', 'random', 'ties', 'all_equal')

def require(condition, message):
    if not condition:
        raise ValueError(message)

def score(cases):
    result = {}
    for metric in ('cpu_us', 'wall_ns'):
        times = {}
        for name in CASES:
            times[name] = {}
            for arm in ARMS:
                batches = [int(row[f'{arm}_{metric}']) for row in cases[name]]
                require(len(batches) == 90 and min(batches)>0, 'invalid batch')
                denominator = 3 * (1 if metric == 'cpu_us' else 1000)
                times[name][arm] = statistics.median(batches) / denominator
        times['sum'] = {arm: sum(times[name][arm] for name in CASES) for arm in ARMS}
        changes = {
            name: {arm: 100*(1-values['C3']/values[arm]) for arm in ARMS if arm!='C3'}
            for name, values in times.items()
        }
        result[metric.split('_')[0]] = {
            'median_us_per_call': times, 'C3_reduction_percent': changes
        }
    cpu = result['cpu']['C3_reduction_percent']
    result['cpu_gates'] = {
        'at_most_10pct_over_original_each': all(cpu[name]['V20.10'] >= -10 for name in CASES),
        'at_most_5pct_over_C1_each': all(cpu[name]['C1'] >= -5 for name in CASES),
        'at_most_5pct_over_C2_each': all(cpu[name]['C2'] >= -5 for name in CASES),
        'at_least_5pct_below_C1_sum': cpu['sum']['C1'] >= 5,
        'at_least_5pct_below_C2_sum': cpu['sum']['C2'] >= 5
    }
    return result

def verify():
    cases = defaultdict(list)
    with (ROOT/'samples.csv').open(newline='') as stream:
        for row in csv.DictReader(stream):
            cases[row['case']].append(row)
    require(set(cases)==set(CASES), 'fixture list differs')
    for rows in cases.values():
        require(len(rows)==90, 'missing or extra rows')
        for trial in range(3):
            block_rows=[row for row in rows if int(row['trial'])==trial]
            require(sorted(int(r['block']) for r in block_rows)==list(range(30)), 'incorrect block count')
            positions, pairs = Counter(), Counter()
            for row in block_rows:
                order = row['order']
                require(sorted(order)==list('012345'), 'incorrect timing order')
                positions.update(enumerate(order))
                pairs.update(zip(order,order[1:]))
            require(len(positions)==36 and set(positions.values())=={5}, 'unbalanced positions')
            require(len(pairs)==30 and set(pairs.values())=={5}, 'unbalanced predecessors')
    result = score(cases)
    result['samples_sha256']=hashlib.sha256((ROOT/'samples.csv').read_bytes()).hexdigest()
    return result

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repeat', action='store_true', help='Recompute the second run')
    if parser.parse_args().repeat:
        ROOT = ROOT / 'repeat'
    actual=verify()
    expected=json.loads((ROOT/'summary.json').read_text())
    require(actual==expected, 'summary differs from recomputed result')
    print('Verified 450 blocks, 2,700 batches and 8,100 timed calls')
    for metric in ('cpu','wall'):
        for arm,change in actual[metric]['C3_reduction_percent']['sum'].items():
            print(f'{metric} C3 reduction vs {arm} = {change:.2f}%')
    print('CPU gates',actual['cpu_gates'])
