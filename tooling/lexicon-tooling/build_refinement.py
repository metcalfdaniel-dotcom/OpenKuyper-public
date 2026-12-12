from pathlib import Path
import json,re,hashlib,csv,collections
ROOT=Path(__file__).parent;OUT=ROOT/'output';OUT.mkdir(exist_ok=True)
OLD=ROOT.parent/'battery'; scans=json.loads(Path('/data/calque-audit/image_sources.json').read_text())
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
# Transcribed by direct visual reading of the canonical print images this run.
# These are short evidence excerpts, not a complete source transcription/alignment.
D=[
(95,'waar in de derde plaats nog bij komt','acceptable','period-register','Retain unless Daniel requests smoothing. The addition is expressed awkwardly but intelligibly; the proposed wording is stylistic, not a demonstrated correction.',None),
(95,'pasklaar moet zijn','confirmed_error','idiom','English confuses making an idea fit a case with making something to measure. A contextual idiom repair is warranted.','made to fit'),
(96,'hangt saam met','acceptable','period-register','Hangs together with conveys the connection. Replacing it with is bound up with is optional stylistic intervention.',None),
(98,'komt dan eerst aan de orde','confirmed_error','idiom','The bandage becomes called for; comes into order gives the wrong English idiom.','is called for'),
(98,'niet een integreerend deel van het lichaam vormt','confirmed_error','word-choice','The claim is about being a constituent part, not performing an integrating action.','an integral part'),
(101,'De religie kan bij deze geschillen gaan meespreken.','confirmed_error','idiom','Religion begins to play a part in these disputes; it is not speaking alongside disputes.','play a part in these disputes'),
(104,'moest én individueel én gemeenschappelijk een hoogere macht tot gelding komen','confirmed_error','idiom','A higher power must become effective or assert itself. Come to validity is not the relevant English expression.','assert itself'),
(106,'haar organisch wezen nog niet in beeld kunnen brengen','confirmed_error','idiom','Into image leaves the Dutch construction untranslated. Preserve the organic-being claim when revising the full clause.','give visible expression to its organic being'),
(107,'internationale verbroedering','unresolved','historical-terminology','Brothering may be a historical formation; brotherhood or fraternization are options. Check period attestation and project usage rather than silently modernizing.',None),
(109,'de ijzervreters','unresolved','historical-epithet','The Dutch is an epithet for bellicose men. Fire-eaters may convey the idiom, but literal iron-eaters may be intentional. No period-English authority was established in this pass.',None),
(110,'den onnoozele slag op slag het kind van de rekening te maken','confirmed_error','idiom','Dutch idiom makes the innocent person bear the cost. Child of the account does not communicate that sense. Preserve repeated harm (slag op slag) in the sentence.','the person left bearing the cost'),
(112,'alsof de zondepassie in het hart der volken bezworen zou zijn','unresolved','period-register','The source describes quelling or laying a passion. Laid may carry an older sense; subdued/quelled are clearer but require register review.',None),
(113,'Echtbreuk en wat hiermede saamhangt','acceptable','period-register','Hangs together with expresses the accompanying conduct. No source-dependent error is demonstrated.',None),
(113,'en veel dikker is zijn band geslagen, dan het crediet van onze burgerdeugd','confirmed_error','metaphor','The print says thicker (dikker), not tighter. The binding/book metaphor needs a clause-level repair; do not replace it with a modern accounting paraphrase or a blind substring edit.',None),
(114,'de bezielde en onbezielde vrucht','unresolved','historical-theology','This occurs in Kouwer\'s quoted address. It concerns ensouled/unensouled unborn life, not ordinary animated/inanimate fruit. Options: retain period terminology with a note; use ensouled/unensouled with an editorial note; defer pending lexical review. Recommend source-explicit review, no automatic change.',None),
(117,'een correcter diplomatieke verhouding intrad','confirmed_error','idiom','The English entered lacks the sense of a state of affairs coming about. Use an idiomatic full-clause formulation without importing a stronger ethical claim.','more proper diplomatic relations emerged'),
(118,'Waterloo heeft over het lot van Europa beslist','confirmed_error','grammar','Decide the fate takes a direct object in this construction. Dutch over should not be carried mechanically.','decided the fate'),
(120,'in den regel','confirmed_error','idiom','This is the ordinary adverbial idiom as a rule, not in the rule.','as a rule'),
(122,'het zondebederf niet kunnen aflaten','unresolved','theological-meaning','Cannot let go and cannot leave out of account are not interchangeable. The difficult wording requires a contextual/historical sense check. The original suggested replacement is withdrawn from actionable suggestions.',None),
(123,'de gevoelszenuwen','unresolved','historical-terminology','Sensory nerves is a plausible technical equivalent, but feeling nerves may be historical English. Verify sanctioned terminology and attestation before calling the existing wording erroneous.',None),
(124,'wordt ons betuigd, in het minst niet','confirmed_error','grammar','In this sentence the report bears witness to something; we are not testified is an ill-formed passive. Repair the clause while preserving the negation.','we are not told'),
(125,'dat Noach het eenige gezin was','confirmed_error','reference','Dutch uses Noah metonymically for his household; the English currently identifies a person as a family. Noah\'s was the only family repairs that category mismatch.','Noah’s was the only family'),
(126,'op zich zelfstaande personen','unresolved','philosophical-terminology','The independently existing persons contrast with natural family relations. Self-standing can preserve a philosophical distinction that independent individuals may flatten. No replacement is prescribed.',None),
(130,'op één lijn zou zijn te stellen','confirmed_error','idiom','The passage compares the American and French revolutions. English needs the idiom placed on the same footing, not set on one line.','placed on the same footing as'),
(131,'in ons eigen werelddeel','acceptable','period-register','World-part is a transparent compound for a continent/part of the world. A source-dependent error is not demonstrated. Period attestation was not checked; retain provisionally rather than require modernization.',None),
(132,'En hieruit verklaart het zich','confirmed_error','grammar','The explanatory Dutch reflexive does not license from this it explains itself in English. Revise the full construction, preserving the explanatory connection.','this explains'),
]
r=json.loads((OLD/'battery-results.json').read_text());findings=r['corpus']['findings'];assert len(D)==len(findings)==26
sections={}
for label in 'ABC':
 raw=json.loads((OLD/'raw'/f'post-{label}.json').read_text());assert not raw['markdown']['truncated'] and not raw['markdown']['unknown_block_ids']
 text=raw['markdown']['markdown']
 for n,h,anchor,body in re.findall(r'^# §(\d+)\. ([^\n]+)\n<synced_block_reference url="([^"]+)">\n(.*?)\n</synced_block_reference>',text,re.S|re.M):
  sections[int(n)]={'post':label,'heading':h,'anchor':anchor,'text':'\n'.join(l[1:] if l.startswith('\t') else l for l in body.splitlines())}
packets=[]
for i,(f,d) in enumerate(zip(findings,D),1):
 page,nl,label,kind,reason,proposal=d;s=sections[f['section']];body=s['text'];a=body.index(f['match']);b=a+len(f['match']);lo=body.rfind('\n\n',0,a)+2 if '\n\n' in body[:a] else 0;hi=body.find('\n\n',b);hi=len(body) if hi<0 else hi
 p={'id':f'CH3-{i:03}','section':f['section'],'post':f['post'],'english_page_url':f['url'],'english_section_anchor':s['anchor'],'section_snapshot_sha256':sha(body),'offset_basis':'Unicode code points in preserved synced-section body','match_start':a,'match_end':b,'match':body[a:b],'paragraph_ordinal':body[:a].count('\n\n')+1,'english_context':body[lo:hi],'english_context_sha256':sha(body[lo:hi]),'source_print_page':page,'source_page_url':scans[str(page)],'source_image_sha256':hashlib.sha256(Path(f'/data/calque-audit/images/{page}.png').read_bytes()).hexdigest(),'source_excerpt':nl,'source_evidence':'visually transcribed from canonical R page image; short excerpt only','alignment_status':'manual excerpt-to-context; no exhaustive sentence/paragraph alignment','category':kind,'review_label':label,'reviewer':'Notion AI; provisional source-based triage, not Daniel approval','rationale':reason,'original_unvalidated_suggestions':f['suggestions'],'current_proposal':proposal,'proposal_status':'not approved; clause-level and terminology clearance required','protected_quotation':i==15,'terminology_clearance':'not established by this pass; check section notes and the consolidated lexicon before editing','approval':None,'write_permitted':False}
 packets.append(p)
(OUT/'review-packets.json').write_text(json.dumps(packets,ensure_ascii=False,indent=2))
(OUT/'section-snapshots.json').write_text(json.dumps(sections,ensure_ascii=False,indent=2))
# Exact reviewed-context decisions; no global suppressions based on an ambiguous string.
rules=[]
for p in packets:
 rules.append({'id':p['id'],'phrase':p['match'],'class':p['category'],'review_label':p['review_label'],'context_sha256':p['english_context_sha256'],'suggestion':p['current_proposal'],'scope':'reviewed context only','action':'report-only'})
(ROOT/'rules-v2.json').write_text(json.dumps({'version':'2.0','rules':rules},ensure_ascii=False,indent=2))
with (OUT/'review-queue.csv').open('w',newline='') as f:
 fields=['id','section','match','review_label','category','source_print_page','source_excerpt','rationale','current_proposal','protected_quotation','source_page_url','english_section_anchor','terminology_clearance','write_permitted'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:p[k] for k in fields} for p in packets)
report=['# Source-linked review queue — Chapter III','', 'Provisional AI triage of stored staged snapshots. No source, English, publication, comments, status, lexicon, or approvals changed. English pages are read-only evidence. Any future Notion review comment must target the Dutch chunk and quote NL → EN, per the Ruleset.','', 'Each packet distinguishes a defective reading from a justified replacement. Confirmed error means a source-supported defect identified by this pass; it is NOT editorial approval. Lexicon and Translator’s Notes clearance is outstanding before applying proposals.','', '## Findings','']
for p in packets:
 report += [f"### {p['id']} · §{p['section']} · {p['review_label']}",f"**Dutch, printed p. {p['source_print_page']}:** {p['source_excerpt']}",f"**English match:** {p['match']}",f"**Context:** {p['english_context']}",f"**Judgment:** {p['rationale']}",f"**Proposal:** {p['current_proposal'] or 'None prescribed; see judgment.'} — not approved.",f"**Source:** <mention url=\"{p['source_page_url']}\">Printed p. {p['source_print_page']}</mention>",f"**English anchor:** <mention url=\"{p['english_section_anchor']}\">English §{p['section']}</mention>",'']
(OUT/'REVIEW-QUEUE.md').write_text('\n\n'.join(report))
print(json.dumps({'packets':len(packets),'labels':dict(collections.Counter(p['review_label'] for p in packets)),'all_writes_disabled':all(not p['write_permitted'] for p in packets)},indent=2))

from lexicon.enrich_queue import enrich
enrich()
