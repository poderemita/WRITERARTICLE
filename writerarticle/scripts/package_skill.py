"""Export a validated skill on request; never use an archive as its runtime."""
from pathlib import Path
import argparse,os,tempfile,zipfile
from validate_distribution import validate
ROOT=Path(__file__).resolve().parents[1]
def export(output,root=ROOT):
    root=Path(root).resolve();output=Path(output).resolve()
    if output==root or root in output.parents:raise ValueError('Export destination must be outside the skill')
    if output.suffix.lower()!='.zip':raise ValueError('Export destination must end in .zip')
    errors=validate(root)
    if errors:raise ValueError('Distribution validation failed: '+'; '.join(errors))
    output.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(suffix='.zip',dir=output.parent);os.close(fd)
    try:
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
            for p in sorted(root.rglob('*')):
                if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':z.write(p,(Path(root.name)/p.relative_to(root)).as_posix())
        with zipfile.ZipFile(tmp) as z:
            if z.testzip():raise ValueError('Export archive integrity failed')
        os.replace(tmp,output)
    finally:
        if Path(tmp).exists():Path(tmp).unlink()
    return output
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);a=ap.parse_args();print(export(a.output))
if __name__=='__main__':main()
