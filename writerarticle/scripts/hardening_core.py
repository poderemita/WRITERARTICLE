#!/usr/bin/env python3
"""Deterministic hardening primitives for autonomous skill execution."""
from __future__ import annotations
from pathlib import Path
import argparse, hashlib, json, sys
ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/'config'/'hardening.json').read_text(encoding='utf-8'))

def _canon_obj(obj,key=None):
    if isinstance(obj,dict):
        return {k:_canon_obj(obj[k],k) for k in sorted(obj)}
    if isinstance(obj,list):
        vals=[_canon_obj(x,key) for x in obj]
        if key in set(CFG.get('fingerprints',{}).get('order_insensitive_keys',[])):
            return sorted(vals,key=lambda x: json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False))
        return vals
    return obj

def canonical(obj): return json.dumps(_canon_obj(obj),sort_keys=True,separators=(',',':'),ensure_ascii=False)
def fingerprint(obj): return hashlib.sha256(canonical(obj).encode('utf-8')).hexdigest()

def decision_fingerprints(payload):
    return {f'{k}_fingerprint':fingerprint(payload.get(k,{})) for k in ('input','evidence','decision','artifact')}

def _get(obj,path):
    cur=obj
    for part in path.split('.'):
        if isinstance(cur,dict) and part in cur: cur=cur[part]
        else: return None
    return cur

def validate_variation(base,candidate,contract):
    errors=[]
    classes={k:set(contract.get(k.lower(),[])) for k in ('LOCKED','CONTROLLED','FREE','FORBIDDEN')}
    for p in classes['LOCKED']:
        if _get(base,p)!=_get(candidate,p): errors.append(f'LOCKED field changed: {p}')
    for p in classes['FORBIDDEN']:
        bv,cv=_get(base,p),_get(candidate,p)
        if cv not in (None,'',[],{}) and cv!=bv: errors.append(f'FORBIDDEN field populated/changed: {p}')
    if contract.get('strict_unclassified_changes',CFG.get('strict_unclassified_changes',True)):
        declared=set().union(*classes.values())
        def flatten(o,p=''):
            out={}
            if isinstance(o,dict):
                for k,v in o.items(): out.update(flatten(v,f'{p}.{k}' if p else k))
            else: out[p]=o
            return out
        a,b=flatten(base),flatten(candidate)
        for p in set(a)|set(b):
            if a.get(p)!=b.get(p) and not any(p==d or p.startswith(d+'.') for d in declared):
                errors.append(f'Unclassified field changed: {p}')
    return (not errors),errors

def choose_evidence(candidates,volatile=True):
    """Return best evidence by authority, freshness and historical-source penalty."""
    if not candidates: return None
    rank={v:i for i,v in enumerate(CFG.get('authority_order',[]))}
    def score(x):
        cls=x.get('authority_class','historical')
        authority=-rank.get(cls,999)
        current=1 if x.get('current',False) else 0
        historical_penalty=-2 if volatile and cls=='historical' else 0
        return (authority,current,historical_penalty,str(x.get('verified_at','')))
    return max(candidates,key=score)

def validate_state_projection(domain_state,loop_state):
    p=CFG.get('state_projection',{})
    allowed=p.get(domain_state)
    if allowed is None: return False
    if isinstance(allowed,str): allowed=[allowed]
    return loop_state in allowed

def impacted_nodes(dag,changed):
    nodes=dag.get('nodes',{})
    impacted=set(changed)
    progress=True
    while progress:
        progress=False
        for n,spec in nodes.items():
            if n in impacted: continue
            if any(dep in impacted for dep in spec.get('depends_on',[])):
                impacted.add(n); progress=True
    return sorted(impacted)

def main():
    ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest='cmd',required=True)
    f=sub.add_parser('fingerprint'); f.add_argument('json_file')
    v=sub.add_parser('variation'); v.add_argument('base'); v.add_argument('candidate'); v.add_argument('contract')
    d=sub.add_parser('dag'); d.add_argument('dag'); d.add_argument('--changed',nargs='+',required=True)
    a=ap.parse_args()
    if a.cmd=='fingerprint':
        obj=json.loads(Path(a.json_file).read_text(encoding='utf-8')); print(json.dumps(decision_fingerprints(obj),indent=2))
    elif a.cmd=='variation':
        base=json.loads(Path(a.base).read_text(encoding='utf-8')); cand=json.loads(Path(a.candidate).read_text(encoding='utf-8')); con=json.loads(Path(a.contract).read_text(encoding='utf-8')); ok,errs=validate_variation(base,cand,con); print('PASS' if ok else 'FAIL'); [print(e) for e in errs]; raise SystemExit(0 if ok else 1)
    else:
        dag=json.loads(Path(a.dag).read_text(encoding='utf-8')); print(json.dumps({'impacted':impacted_nodes(dag,a.changed)},indent=2))
if __name__=='__main__': main()
