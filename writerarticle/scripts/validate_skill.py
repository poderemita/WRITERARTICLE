#!/usr/bin/env python3
"""Validate the structural invariants of writerarticle."""
from pathlib import Path
import json, re, sys, subprocess

root = Path(__file__).resolve().parents[1]
errors = []

skill_files = list(root.rglob('SKILL.md')) + list(root.rglob('skill.md'))
# de-duplicate case-equivalent paths
skill_files = list({str(p.resolve()): p for p in skill_files}.values())
if len(skill_files) != 1:
    errors.append(f'Expected exactly one SKILL.md, found {len(skill_files)}')

skill = root / 'SKILL.md'
if not skill.exists():
    errors.append('Missing root SKILL.md')
else:
    txt = skill.read_text(encoding='utf-8')
    if not txt.startswith('---\n'):
        errors.append('SKILL.md missing YAML front matter')
    if not re.search(r'^name:\s*writerarticle\s*$', txt, flags=re.M):
        errors.append('SKILL.md name missing or incorrect')
    if not re.search(r'^description:\s*.+$', txt, flags=re.M):
        errors.append('SKILL.md description missing')

for d in ['editorial-engine','templates','scripts']:
    if not (root / d).exists():
        errors.append(f'Missing {d}/')

for jf in root.rglob('*.json'):
    try:
        json.loads(jf.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append(f'Invalid JSON: {jf.relative_to(root)}: {e}')

required = [
    'editorial-engine/research/research-methodology.md',
    'editorial-engine/writing/editorial-methodology.md',
    'editorial-engine/seo/search-methodology.md',
    'editorial-engine/web/web-technical.md',
    'editorial-engine/visuals/visual-editorial-engine.md',
    'editorial-engine/delivery/delivery-engine.md',
    'editorial-engine/qa/final-qa.md',

    'editorial-engine/orchestration/sequential-event-loop.md',
    'config/event-loop.json','scripts/event_loop.py',
    'scripts/new_project.py','scripts/validate_project.py','scripts/validate_delivery.py','scripts/run_regression_suite.py'
]
for rel in required:
    if not (root / rel).exists():
        errors.append(f'Missing required file: {rel}')

# __HARDENING_INTEGRATED__
for rel in ['config/hardening.json','scripts/hardening_core.py','scripts/prompt_lint.py','scripts/run_hardening_regression.py','templates/variation-contract.json','templates/decision-fingerprint.json','templates/delivery-dag.json']:
    if not (root/rel).exists(): errors.append('Missing hardening file: '+rel)
for sc in ['prompt_lint.py','run_hardening_regression.py']:
    if subprocess.run([sys.executable,str(root/'scripts'/sc)],stdout=subprocess.DEVNULL).returncode: errors.append('Hardening check failed: '+sc)

if errors:
    print('VALIDATION FAILED')
    for e in errors:
        print('-', e)
    sys.exit(1)
print('VALIDATION PASSED')
