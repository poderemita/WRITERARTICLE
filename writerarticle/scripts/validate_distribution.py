"""Verify the exact installed/distributed skill without writing to it."""
from pathlib import Path
import argparse, hashlib, json
ROOT=Path(__file__).resolve().parents[1]
def files(root):
    return {p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and p.name!='DISTRIBUTION.json'}
def validate(root=ROOT):
    root=Path(root); errors=[]
    try: manifest=json.loads((root/'DISTRIBUTION.json').read_text(encoding='utf-8'))
    except (ValueError,OSError) as e:return ['Unreadable distribution inventory: '+str(e)]
    expected={x['path']:x for x in manifest.get('files',[])}; actual=files(root)
    if manifest.get("file_count") != len(expected):errors.append("Wrong inventory count")
    if len(expected)!=len(manifest.get('files',[])):errors.append('Duplicate inventory paths')
    if expected.keys()!=actual.keys():errors.append('File inventory differs: '+str(sorted(expected.keys()^actual.keys())))
    for path in expected.keys()&actual.keys():
        raw=actual[path].read_bytes()
        if len(raw)!=expected[path]['size_bytes'] or hashlib.sha256(raw).hexdigest()!=expected[path]['sha256']:errors.append('Changed resource: '+path)
    if not (root/'SKILL.md').is_file() or not (root/'agents/openai.yaml').is_file():errors.append('Missing native entrypoint/UI metadata')
    for p in root.rglob('*'):
        if p.is_dir() and p.name=='memory':errors.append('Unexpected owned memory directory')
        if p.is_file() and p.name in {'init_memory.py','promote_memory.py','validate_memory_events.py'}:errors.append('Unexpected persistent learning writer')
    return errors
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',default=str(ROOT));a=ap.parse_args()
    errors=validate(Path(a.root));print('DISTRIBUTION '+('FAIL' if errors else 'PASS'))
    for e in errors:print(e)
    return bool(errors)
if __name__=='__main__':raise SystemExit(main())
