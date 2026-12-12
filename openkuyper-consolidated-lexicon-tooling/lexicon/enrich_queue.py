from pathlib import Path
import json,collections
from .adapter import Lexicon,fingerprint,SOURCE
ROOT=Path(__file__).parent.parent

def enrich():
 lex=Lexicon();path=ROOT/'output/review-packets.json';packets=json.loads(path.read_text())
 for p in packets:
  hits=lex.match_source(p['source_excerpt'])
  p['lexicon_source_url']=SOURCE;p['lexicon_sha256']=fingerprint();p['lexicon_evidence']=hits
  p['terminology_clearance']='Consolidated lexicon attached where exact source lemmas match; sense/entry-body review and Daniel approval still required. No legacy lookup fallback.'
  p['approval']=None;p['write_permitted']=False
 path.write_text(json.dumps(packets,ensure_ascii=False,indent=2))
 summary={'candidate_count':len(packets),'packets_with_exact_lexicon_hits':sum(bool(p['lexicon_evidence']) for p in packets),'working_rows':len(lex.rows),'source_url':SOURCE,'labels_unchanged':True,'translation_edits':0,'lexicon_sha256':fingerprint(),'snapshot':lex.envelope['retrieved_at'],'coverage':'944 non-Evidence-only working rows at export; exact-lemma live lookup covers historical evidence too; no morphological/synonym inference','conflict_check_scope':'Explicit regression checks for known kring/recht merged-field inconsistencies; not a general prose contradiction detector.'}
 (ROOT/'output/lexicon-integration-evidence.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
 return summary
if __name__=='__main__':print(json.dumps(enrich(),indent=2))
