#!/usr/bin/env python3
"""Lint prompt-control structure and hardening invariants."""
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]; errors=[]
skill=ROOT/'SKILL.md'
if not skill.exists(): errors.append('Missing SKILL.md')
else:
    text=skill.read_text(encoding='utf-8')
    heads=[]
    for i,line in enumerate(text.splitlines(),1):
        m=re.match(r'^(#{1,6})\s+(.+?)\s*$',line)
        if m: heads.append((i,len(m.group(1)),m.group(2)))
    seen={}
    for ln,lvl,h in heads:
        key=(lvl,re.sub(r'\s+',' ',h.strip()).lower())
        if key in seen: errors.append(f'Duplicate heading at lines {seen[key]} and {ln}: {h}')
        else: seen[key]=ln
    nums={}
    for ln,lvl,h in heads:
        m=re.match(r'(?:stage\s+)?(\d+)\s*[.\-—:]',h,re.I)
        if m and lvl<=3:
            k=(lvl,m.group(1))
            if k in nums: errors.append(f'Duplicate numbered phase/stage {m.group(1)} at lines {nums[k]} and {ln}')
            else: nums[k]=ln
    # Scope and wording are evaluated behaviorally; no fixed heading is required.
req=['config/hardening.json','scripts/hardening_core.py','scripts/prompt_lint.py','scripts/run_hardening_regression.py','templates/variation-contract.json','templates/decision-fingerprint.json','templates/delivery-dag.json']
for rel in req:
    if not (ROOT/rel).exists(): errors.append('Missing '+rel)
try:
    cfg=json.loads((ROOT/'config/hardening.json').read_text(encoding='utf-8'))
    if not cfg.get('hardening_core_version'): errors.append('Missing hardening_core_version')
except Exception as e: errors.append('Invalid hardening config: '+str(e))
print('PROMPT LINT','PASSED' if not errors else 'FAILED')
for e in errors: print('ERROR:',e)
raise SystemExit(1 if errors else 0)
