import argparse,json
from pathlib import Path
from .adapter import Lexicon
p=argparse.ArgumentParser();p.add_argument('lemma');p.add_argument('--live',action='store_true');p.add_argument('--with-body',action='store_true');p.add_argument('--out',required=True);a=p.parse_args()
r=Lexicon().lookup(a.lemma,live=a.live,include_body=a.with_body);Path(a.out).write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps({'state':r['state'],'rows':len(r['records']),'mode':r['mode'],'output':a.out}))
