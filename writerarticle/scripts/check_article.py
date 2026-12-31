#!/usr/bin/env python3
"""Conservative local Markdown checks; remote links and deployed metadata are unverified."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
import argparse,re,json

def check(path):
    path=Path(path); errors=[]; warnings=[]; remote=set()
    try: text=path.read_text(encoding='utf-8')
    except (OSError,UnicodeError) as e: return [str(e)],[],[]
    level=0; titles=0; fence=None
    for n,line in enumerate(text.splitlines(),1):
        f=re.match(r'^ {0,3}(`{3,}|~{3,})',line)
        if f:
            marker=f.group(1)
            if fence is None: fence=marker
            elif marker[0]==fence[0] and len(marker)>=len(fence): fence=None
            continue
        if fence: continue
        m=re.match(r'^ {0,3}(#{1,6}) +',line)
        if m:
            current=len(m.group(1));titles+=current==1
            if level and current>level+1: warnings.append(f'line {n}: heading level skipped')
            level=current
        # Inline destinations only; reference-style links and HTML need renderer inspection.
        for m in re.finditer(r'(!?)\[([^\]]*)\]\(<?([^\s)>]+)>?(?: +["\'].*?["\'])?\)',line):
            image,label,target=m.groups(); u=urlsplit(target)
            if image and not label.strip(): warnings.append(f'line {n}: empty alt; confirm decorative intent')
            if u.scheme in {'https','http'}: remote.add(target); continue
            if u.scheme or u.netloc or not u.path: continue
            if u.path.startswith('/'): warnings.append(f'line {n}: site-root URL requires deployed-site check');continue
            if not (path.parent/unquote(u.path)).is_file(): errors.append(f'line {n}: missing local target {target}')
    if titles!=1: warnings.append(f'Expected one H1 article title; found {titles}; confirm destination supplies it')
    warnings.append('Reference links, fragments, HTML, rendered metadata and remote HTTP status require separate verification')
    return errors,warnings,sorted(remote)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('article');a=ap.parse_args();e,w,u=check(a.article)
    print(json.dumps({'status':'FAIL' if e else 'LOCAL_CHECKS_COMPLETE','errors':e,'warnings':w,'remote_links_not_verified':u},indent=2))
    return bool(e)
if __name__=='__main__':raise SystemExit(main())
