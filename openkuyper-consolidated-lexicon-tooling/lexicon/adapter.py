"""Sole-source consolidated lexicon retrieval; never a translation rewriter."""
from pathlib import Path
import json,hashlib,re,unicodedata,datetime
from .refresh import query,get_rows
ROOT=Path(__file__).parent
CONFIG=json.loads((ROOT/'config.json').read_text())
SOURCE=CONFIG['source_url']
def norm(s):return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
def text(prop):
 typ=prop.get('type')
 if typ in ['rich_text','title']:return ''.join(x.get('plain_text',x.get('text',{}).get('content','')) for x in prop.get(typ,[]))
 if typ in ['status','select']:return (prop.get(typ) or {}).get('name')
 if typ=='multi_select':return [x['name'] for x in prop.get(typ,[])]
 return prop.get(typ)
def record(page):
 parent=page.get('parent',{})
 if parent.get('data_source_id')!=SOURCE.removeprefix('collection://'):raise ValueError('Foreign/legacy source refused')
 return {'id':page['id'],'url':page.get('url'),'last_edited_time':page.get('last_edited_time'),'fields':{k:text(v) for k,v in page['properties'].items()},'raw_properties':page['properties'],'source_url':SOURCE}
def snapshot_is_stale():
 d=json.loads((ROOT/'raw/working-rows.json').read_text())
 stamp=datetime.datetime.fromisoformat(d['retrieved_at'])
 age=(datetime.datetime.now(datetime.timezone.utc)-stamp).total_seconds()/3600
 return age>CONFIG['snapshot_max_age_hours']

def fingerprint():
 h=hashlib.sha256()
 for p in [ROOT/'adapter.py',ROOT/'config.json',ROOT/'raw/working-rows.json']+sorted((ROOT/'raw').glob('live-*.json'))+sorted((ROOT/'raw').glob('body-*.json')):
  h.update(p.name.encode());h.update(p.read_bytes())
 return h.hexdigest()
def assess(row,body=None):
 f=row['fields'];status=f.get('Editorial Status');basis=f.get('Authority Basis');preferred=f.get('Preferred English') or '';rules=f.get('Context Rules') or ''
 required=['Dutch Term','Editorial Status','Authority Basis','Treatment','Preferred English']
 missing=[k for k in required if k not in f or f[k] is None]
 if status=='Evidence only' or basis=='Historical evidence':state='evidence-only'
 elif status=='Deprecated':state='deprecated'
 elif missing:state='incomplete-record'
 elif status=='Under Review' or basis=='Unresolved conflict' or preferred.upper().startswith('UNRESOLVED'):state='unresolved-conflict'
 elif status not in CONFIG['approved_statuses']:state='proposed-not-authoritative'
 else:state='approved-guidance'
 hazards=[]
 if f.get('Treatment')=='Contextual (see rules)':hazards.append('sense-selection-required')
 if rules:hazards.append('context-rules-require-review')
 if f.get('Disallowed Variants'):hazards.append('disallowed-variants-kept-verbatim-not-global-bans')
 # Explicit, regression-tested migration inconsistency: do not silently infer which prose wins.
 if norm(f.get('Normalized Lemma') or f.get('Dutch Term') or '')=='kring' and "own circle" in preferred and "own sphere" in rules:
  hazards.append('preferred/context-field-conflict');state='internal-guidance-conflict'
 if norm(f.get('Normalized Lemma') or f.get('Dutch Term') or '')=='recht' and 'law (lowercase)' in preferred and "'Law'" in rules:
  hazards.append('preferred/context-casing-conflict');state='internal-guidance-conflict'
 if body is None:hazards.append('entry-body-not-loaded')
 return {**row,'guidance_state':state,'hazards':hazards,'entry_body':body,'replacement':None,'write_permitted':False,'authority_rule':'Editorial Status gates authority; Verification/Confidence/Sources are evidence descriptors, not approvals','treatment':f.get('Treatment'),'first_occurrence_gloss':f.get('First-occurrence Gloss'),'context_rules':rules,'disallowed_variants_raw':f.get('Disallowed Variants'),'verification':f.get('Verification'),'confidence':f.get('Confidence')}
class Lexicon:
 def __init__(self,path=None):
  self.path=Path(path) if path else ROOT/'raw/working-rows.json'
  self.envelope=json.loads(self.path.read_text())
  if self.envelope['source_url']!=SOURCE:raise ValueError('Foreign snapshot refused')
  self.rows=[record(p) for p in self.envelope['rows']];self.index={}
  for row in self.rows:
   for key in {norm(row['fields'].get('Dutch Term') or ''),norm(row['fields'].get('Normalized Lemma') or '')}:
    if key:self.index.setdefault(key,[]).append(row)
 def lookup(self,lemma,live=False,include_body=False):
  key=norm(lemma);bodymap={}
  if live:
   pages,_=get_rows({'filter':{'or':[{'property':'Dutch Term','title':{'equals':key}},{'property':'Normalized Lemma','rich_text':{'equals':key}}]}})
   cache=ROOT/'raw'/('live-'+hashlib.sha256(key.encode()).hexdigest()[:16]+'.json')
   cache.write_text(json.dumps({'source_url':SOURCE,'lemma':key,'retrieved_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':pages},ensure_ascii=False,indent=2))
   rows=[record(p) for p in pages]
  else:rows=self.index.get(key,[])
  for row in rows:
   bp=ROOT/'raw'/('body-'+row['id']+'.json')
   if bp.exists():bodymap[row['id']]=json.loads(bp.read_text())['markdown']['markdown']
  if include_body:
   import subprocess
   for row in rows:
    # Read consolidated entries only, never any URL mentioned in Source Records.
    bp=ROOT/'raw'/('body-'+row['id']+'.json')
    if live or not bp.exists():
     proc=subprocess.run(['ntn','pages','get',row['id'],'--json'],capture_output=True,text=True,check=True,timeout=90)
     d=json.loads(proc.stdout)
     if d['markdown']['truncated'] or d['markdown']['unknown_block_ids']:raise RuntimeError('Incomplete lexicon entry body')
     bp.write_text(json.dumps(d,ensure_ascii=False,indent=2))
    bodymap[row['id']]=json.loads(bp.read_text())['markdown']['markdown']
  results=[assess(row,bodymap.get(row['id'])) for row in rows]
  eligible=[r for r in results if r['guidance_state']=='approved-guidance']
  ambiguous=len(eligible)>1 and len({r['fields'].get('Preferred English') for r in eligible})>1
  return {'lemma':key,'source_url':SOURCE,'mode':'live-exact-lemma' if live else 'working-snapshot','needs_live_refresh':False if live else snapshot_is_stale(),'snapshot_retrieved_at':self.envelope['retrieved_at'],'historical_coverage':'live lookup includes Evidence only; working snapshot does not','state':'multiple-approved-conflict' if ambiguous else ('found' if results else 'not-found-in-working-snapshot' if not live else 'not-found-in-source'),'records':results,'lexicon_fingerprint':fingerprint(),'replacement':None,'write_permitted':False}
 def match_source(self,dutch):
  # Exact normalized lemmas, longest non-overlapping match; no guessed inflections/variants.
  found=[]
  for key in sorted(self.index,key=lambda k:(-len(k),k)):
   pattern=r'(?<!\w)'+r'[\s\u00a0]+'.join(re.escape(w) for w in key.split())+r'(?!\w)'
   for m in re.finditer(pattern,dutch,re.I):
    if any(m.start()<b and m.end()>a for a,b,_ in found):continue
    found.append((m.start(),m.end(),key))
  return [{'start':a,'end':b,'source_match':dutch[a:b],'lookup':self.lookup(key)} for a,b,key in sorted(found)]
