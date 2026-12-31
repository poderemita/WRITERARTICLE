#!/usr/bin/env python3
"""Validate requested formats, then atomically export a prepared project on request."""
from pathlib import Path
import argparse,os,tempfile,zipfile
from validate_delivery import select_files, FORMATS
def export(project,output,required,articles=(),advanced=False,full=False):
    project=Path(project).resolve(); output=Path(output).resolve()
    if output==project or output.is_relative_to(project): raise ValueError('Archive must be outside project')
    if output.suffix.lower()!='.zip': raise ValueError('Output must be ZIP')
    files,errors=select_files(project,required,articles,advanced,full)
    if errors: raise ValueError('; '.join(errors))
    members = {p.relative_to(project.parent).as_posix():p for p in files}
    output.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=output.parent,suffix='.zip'); os.close(fd)
    try:
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
            for name,p in sorted(members.items()):
                z.write(p,name)
        with zipfile.ZipFile(tmp) as z:
            if sorted(z.namelist()) != sorted(members) or z.testzip():
                raise ValueError('Unexpected or damaged archive members')
        os.replace(tmp,output)
    finally:
        Path(tmp).unlink(missing_ok=True)
    return output
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('project_dir'); ap.add_argument('--output',required=True); ap.add_argument('--require',nargs='+',choices=sorted(FORMATS),required=True); ap.add_argument('--article',action='append',default=[]); ap.add_argument('--advanced',action='store_true'); ap.add_argument('--full',action='store_true'); a=ap.parse_args()
    print(export(a.project_dir,a.output,a.require,a.article,a.advanced,a.full))
if __name__=='__main__': main()
