"""Measure potential reading volume by route, independent of model tokenization."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def report():
    routes = json.loads((ROOT/'config/task-routing.json').read_text(encoding='utf-8'))
    result = {}
    for task,paths in routes.items():
        files = ['SKILL.md'] + (['config/task-routing.json'] if paths else []) + list(dict.fromkeys(paths))
        words = sum(len((ROOT/p).read_text(encoding='utf-8').split()) for p in files)
        result[task] = dict(files=len(files),words=words)
    return result

if __name__ == '__main__':
    print(json.dumps(report(),indent=2))
