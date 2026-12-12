"""Read-only triage + pure candidate patch builder. No network or project writes."""
import hashlib,json,re
from pathlib import Path
from lexicon.adapter import Lexicon, fingerprint as lexicon_version, snapshot_is_stale
ROOT=Path(__file__).parent
sha=lambda text:hashlib.sha256(text.encode()).hexdigest()
RULE_BYTES=(ROOT/'rules-v2.json').read_bytes()
RULE_HASH=hashlib.sha256(RULE_BYTES).hexdigest()
RULES=json.loads(RULE_BYTES)['rules']

def context_at(text,start,end):
 lo=text.rfind('\n\n',0,start)+2 if '\n\n' in text[:start] else 0
 hi=text.find('\n\n',end)
 return text[lo:len(text) if hi<0 else hi]

def scan(text,protected_spans=None):
 """Offsets always index the unchanged original text, not a normalized copy."""
 out=[];seen=set()
 for rule in RULES:
  pattern=r'(?<!\w)'+r'[\s\u00a0]+'.join(re.escape(w) for w in rule['phrase'].split())+r'(?!\w)'
  for m in re.finditer(pattern,text,re.I):
   key=(m.start(),m.end())
   if key in seen:continue
   seen.add(key)
   quote_scope_verified=protected_spans is not None
   protected=any(m.start()<b and m.end()>a for a,b in (protected_spans or ()))
   context_hash=sha(context_at(text,*key))
   # A repeated phrase may have multiple occurrence-specific decisions.
   # Select a matching context before deduplicating its visible occurrence.
   applicable=[r for r in RULES if r['phrase'].casefold()==rule['phrase'].casefold() and r['context_sha256']==context_hash]
   selected=applicable[0] if applicable else rule
   known=bool(applicable)
   rule=selected
   # Unknown contexts never inherit an acceptance, rejection, or replacement.
   label=rule['review_label'] if known else 'unresolved'
   out.append(dict(rule_id=rule['id'],start=m.start(),end=m.end(),match=m.group(),
                   context_status='reviewed' if known else 'new-context',label=label,
                   protected=protected,quote_scope_verified=quote_scope_verified,suggestion=rule['suggestion'] if known and label=='confirmed_error' and not protected and quote_scope_verified else None,
                   action='report-only',write_permitted=False))
 return sorted(out,key=lambda x:x['start'])

def foreign_quote_policy(text,quote):
 """Language/argument/length annotations supplied by reviewer, never guessed.
     Missing metadata -> review, not a false pass. This is a bounded policy check,
     not a general detector of every quotation or its language.
 """
 for k in ['start','end','language','argument_bearing','long']:
  if k not in quote:return {'status':'needs-metadata','action':'review'}
 a,b=quote['start'],quote['end']
 if not 0<=a<b<=len(text):return {'status':'invalid-span','action':'review'}
 if quote['language']!='de' or not quote['argument_bearing']:return {'status':'not-applicable','action':'none'}
 if quote['long']:
  ok=bool(quote.get('english_in_body') and quote.get('original_in_note') and quote.get('editorial_explanation'))
 else:
  tail=text[b:]
  # Ignore closing emphasis/curly quote markup, but do not jump over a note marker.
  tail=re.sub(r'^(?:\s|</?i>|\*|”|"|’)+','',tail)
  has_immediate=re.match(r'^\([^\n)]+\)',tail) is not None
  # Content must be explicitly verified as English; parentheses alone prove nothing.
  ok=bool(has_immediate and quote.get('inline_english_verified') and quote.get('linked_note_verified') and quote.get('editorial_explanation'))
 return {'status':'pass' if ok else 'policy-review','action':'none' if ok else 'review','reason':'Short argument-bearing German: original, immediate English in parentheses, linked editorial note; long quotation has separate branch.'}

def propose_patch(text,source_image_hash,edit,approval=None,protected_spans=None,invariant=None):
 """Returns an uncommitted string only. Production transaction NOT implemented.
     Approval must bind exact offsets, old/new text, EN/source snapshots and rules.
 """
 if not approval:return {'status':'blocked-no-approval','text':text}
 if snapshot_is_stale():return {'status':'blocked-stale-lexicon','text':text}
 if protected_spans is None:return {'status':'blocked-unknown-quote-scope','text':text}
 if not re.fullmatch(r'[0-9a-f]{64}',source_image_hash or ''):return {'status':'blocked-source-evidence','text':text}
 required={'snapshot_sha256':sha(text),'source_image_sha256':source_image_hash,
           'rules_sha256':RULE_HASH,'lexicon_sha256':lexicon_version(),'start':edit['start'],'end':edit['end'],
           'old':edit['old'],'new':edit['new']}
 if any(approval.get(k)!=v for k,v in required.items()):return {'status':'blocked-binding','text':text}
 if not approval.get('explicit_approval'):return {'status':'blocked-no-approval','text':text}
 a,b=edit['start'],edit['end']
 if not 0<=a<b<=len(text) or text[a:b]!=edit['old']:return {'status':'blocked-span','text':text}
 if any(a<y and b>x for x,y in protected_spans):return {'status':'blocked-protected','text':text}
 proposal=text[:a]+edit['new']+text[b:]
 if text.count('\n\n')!=proposal.count('\n\n'):return {'status':'blocked-paragraph-change','text':text}
 neg=lambda s:re.findall(r'\b(?:not|never|no|neither|nor)\b',s,re.I)
 if neg(text)!=neg(proposal):return {'status':'blocked-negation-change','text':text}
 if invariant is not None and not invariant(text,proposal):return {'status':'blocked-invariant','text':text}
 # This narrow check never asserts meaning equivalence; source/editorial recheck required.
 return {'status':'candidate-only','text':proposal,'changes':1,'source_recheck_required':True,'write_permitted':False}

def repair_session(text,source_image_hash,steps,max_passes=3,protected_spans=None):
 """All-or-nothing, bounded, in-memory rehearsal. Each step needs its own
     snapshot-bound approval. No inferred approvals and no project writes.
     Quote spans are valid only for the initial snapshot: after any step, the
     next step must supply freshly reviewed spans, never reused offsets.
 """
 import collections
 original=text;history=[];seen={sha(text)}
 if len(steps)>max_passes:return {'status':'blocked-budget','text':original,'history':[],'write_permitted':False}
 if not steps:return {'status':'no-op','text':text,'history':[],'write_permitted':False}
 def occurrences(needle,haystack):
  pattern=r'(?<!\w)'+r'[\s\u00a0]+'.join(re.escape(w) for w in needle.split())+r'(?!\w)'
  return len(list(re.finditer(pattern,haystack,re.I)))
 for stepno,step in enumerate(steps):
  spans=step.get('protected_spans',protected_spans if stepno==0 else None)
  result=propose_patch(text,source_image_hash,step['edit'],step.get('approval'),spans)
  if result['status']!='candidate-only':return {'status':result['status'],'text':original,'history':history,'rolled_back':True,'write_permitted':False}
  candidate=result['text']
  if sha(candidate) in seen:return {'status':'blocked-cycle','text':original,'history':history,'write_permitted':False}
  if occurrences(step['edit']['old'],candidate)!=occurrences(step['edit']['old'],text)-1:
   return {'status':'blocked-target-recheck','text':original,'history':history,'write_permitted':False}
  norm=lambda s:' '.join(s.casefold().split())
  counts=lambda s:collections.Counter(norm(x['match']) for x in scan(s))
  if counts(candidate)-counts(text):return {'status':'blocked-new-pattern','text':original,'history':history,'write_permitted':False}
  history.append({'pass':stepno+1,'before_sha256':sha(text),'after_sha256':sha(candidate),'target_rechecked':True,'new_known_patterns':False})
  seen.add(sha(candidate));text=candidate
 return {'status':'ready-for-source-review','text':text,'history':history,'source_recheck_required':True,'write_permitted':False}


def scan_bilingual(dutch,english,protected_spans=None):
 """Source excerpt must be supplied by the reviewer; never infer Dutch from EN.
      Lexicon hits retrieve guidance; they do not certify sense or authorize edits.
 """
 lex=Lexicon()
 return {'english_pattern_findings':scan(english,protected_spans),
         'lexicon_findings':lex.match_source(dutch),
         'lexicon_source':lex.envelope['source_url'],
         'lexicon_sha256':lexicon_version(),'needs_live_refresh':snapshot_is_stale(),
         'alignment_scope':'caller-supplied source excerpt and English context; no inferred alignment',
         'write_permitted':False}
