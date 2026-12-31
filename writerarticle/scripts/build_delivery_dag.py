#!/usr/bin/env python3
from pathlib import Path
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
from hardening_core import impacted_nodes
ap=argparse.ArgumentParser(); ap.add_argument('dag'); ap.add_argument('--changed',nargs='+',required=True); a=ap.parse_args()
dag=json.loads(Path(a.dag).read_text(encoding='utf-8'))
print(json.dumps({'changed':a.changed,'invalidate_and_rebuild':impacted_nodes(dag,a.changed)},indent=2))
