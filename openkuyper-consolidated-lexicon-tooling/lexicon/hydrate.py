from concurrent.futures import ThreadPoolExecutor
from .adapter import Lexicon,ROOT,query
import json
lex=Lexicon()
def hydrate(term):
 r=lex.lookup(term,live=True,include_body=True)
 return {'term':term,'states':[x['guidance_state'] for x in r['records']]}
with ThreadPoolExecutor(max_workers=4) as ex:
 results=list(ex.map(hydrate,['kring','recht','overheid','gemeene gratie','verband','natuurrecht']))
example=query({'page_size':1,'filter':{'property':'Editorial Status','status':{'equals':'Evidence only'}}})
(ROOT/'raw/evidence-only-sample.json').write_text(json.dumps(example,ensure_ascii=False,indent=2))
print(json.dumps(results,ensure_ascii=False))
