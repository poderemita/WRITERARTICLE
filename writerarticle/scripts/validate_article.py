#!/usr/bin/env python3
"""Validate every constraint used by the bundled article schema, without dependencies."""
from pathlib import Path
import argparse, json
SCHEMA = Path(__file__).resolve().parents[1]/'schemas/article.schema.json'
def check(value, schema, path='$'):
    supported={'$schema','title','type','required','properties','const','minLength','items','minItems'}
    unknown=set(schema)-supported
    if unknown: return [f'{path}: unsupported schema keywords {sorted(unknown)}']
    errors=[]
    types={'boolean':lambda v:type(v) is bool,'object':lambda v:isinstance(v,dict),'array':lambda v:isinstance(v,list),'string':lambda v:isinstance(v,str),'integer':lambda v:type(v) is int,'null':lambda v:v is None}
    names=schema.get('type',[]); names=[names] if isinstance(names,str) else names
    if names and not any(types[t](value) for t in names): return [f'{path}: expected {names}']
    if 'const' in schema and (type(value)!=type(schema['const']) or value!=schema['const']): errors.append(f'{path}: wrong constant')
    if isinstance(value,str) and len(value)<schema.get('minLength',0): errors.append(f'{path}: string too short')
    if isinstance(value,dict):
        errors += [f'{path}.{k}: required' for k in schema.get('required',[]) if k not in value]
        for k,sub in schema.get('properties',{}).items():
            if k in value: errors += check(value[k],sub,path+'.'+k)
    if isinstance(value,list):
        if len(value)<schema.get('minItems',0): errors.append(f'{path}: array too short')
        for i,item in enumerate(value): errors += check(item,schema.get('items',{}),f'{path}[{i}]')
    return errors
def validate(article):
    try: return check(json.loads(Path(article).read_text(encoding='utf-8')),json.loads(SCHEMA.read_text(encoding='utf-8')))
    except (OSError,ValueError) as e: return [str(e)]
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('article'); a=ap.parse_args(); errors=validate(a.article)
    print('ARTICLE VALIDATION '+('FAILED' if errors else 'PASSED'))
    for e in errors: print('ERROR:',e)
    return bool(errors)
if __name__=='__main__': raise SystemExit(main())
