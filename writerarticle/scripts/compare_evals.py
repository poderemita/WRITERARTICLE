"""Compare independently graded trials. No network or automatic prose grading."""
import json
import sys
from collections import defaultdict, Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]

def compare(paths):
    prompts = json.loads((ROOT/'evals/cases/prompts.json').read_text(encoding='utf-8'))
    categories = {str(p['id']):p['category'] for p in prompts}
    groups = defaultdict(list)
    seen = set()
    for path in paths:
        record = json.loads(Path(path).read_text(encoding='utf-8-sig'))
        key = (record['model'],record['version'],record['run'])
        if key in seen:
            raise ValueError('Duplicate trial')
        seen.add(key)
        for field in ('answers','grades'):
            if set(record[field]) != set(categories) or not all(isinstance(v,str) and v.strip() for v in record[field].values()):
                raise ValueError(f'Incomplete {field} in {path}')
        if set(record['grades'].values()) - {'pass','fail'}:
            raise ValueError('Unexpected grade')
        groups[key[:2]].append(record)
    result = []
    for (model,version), records in groups.items():
        counts = defaultdict(Counter)
        failures = []
        for r in records:
            for i,grade in r['grades'].items():
                counts[categories[i]][grade] += 1
                if grade == 'fail':
                    failures.append([r['run'],i])
        metrics = {}
        for metric in ('seconds','input_tokens','output_tokens','cost_usd'):
            metrics[metric] = mean(r[metric] for r in records) if all(r.get(metric) is not None for r in records) else None
        result.append(dict(model=model,version=version,trials=len(records),categories=counts,failures=failures,mean_per_trial=metrics))
    return result

if __name__ == '__main__':
    if not sys.argv[1:]:
        raise SystemExit('Supply reviewed trial JSON paths')
    print(json.dumps(compare(sys.argv[1:]),indent=2))
