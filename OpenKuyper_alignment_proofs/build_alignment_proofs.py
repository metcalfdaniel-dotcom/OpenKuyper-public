from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer
from reportlab.lib.utils import ImageReader
from reportlab.lib.enums import TA_JUSTIFY
from xml.sax.saxutils import escape
import pymupdf as fitz
import base64,io,json,re,hashlib,zipfile,shutil

OUT=Path('/data/OpenKuyper_alignment_proofs');OUT.mkdir(exist_ok=True)
src=Path('/data/Kuyper_original.html')
soup=BeautifulSoup(src.read_text(),'html.parser');rows=soup.select('.row')
fonts='/usr/share/fonts/msttcore/'
for name,file in [('Georgia','georgia.ttf'),('GeorgiaItalic','georgiai.ttf'),('GeorgiaBold','georgiab.ttf'),('GeorgiaBoldItalic','georgiaz.ttf')]:
 pdfmetrics.registerFont(TTFont(name,fonts+file))
pdfmetrics.registerFontFamily('Georgia',normal='Georgia',bold='GeorgiaBold',italic='GeorgiaItalic',boldItalic='GeorgiaBoldItalic')

def paras(col):return [str(p) for p in col.find_all('p',recursive=False)]
def plain(p):return BeautifulSoup(p,'html.parser').get_text(' ',strip=True)
def img(i):return Image.open(io.BytesIO(base64.b64decode(rows[i].img['src'].split(',')[1]))).convert('RGB')
# Exact, manually checked bilingual boundary. The source page ends inside a sentence.
nl0=paras(rows[0].select_one('.c-nl')); en0=paras(rows[0].select_one('.c-en'))
cut='our fathers had upheld in the sixteenth century'
assert cut in en0[2]
en0=en0[:2]+[en0[2].split(cut)[0].rstrip()+'</p>']
assert plain(en0[-1]).endswith('for what')
# This is source text already present on p. VIII, not missing translation.
next_source=rows[1].select_one('.c-nl').get_text(' ',strip=True)
assert next_source.startswith('onze vaderen in de 16e eeuw')
# Preserve every paragraph in the complete Ch II section 4, joining only the
# Dutch paragraph cut at the printed p. 92/93 boundary (with one word space).
nl4=paras(rows[97].select_one('.c-nl'));nxt=paras(rows[98].select_one('.c-nl'))
assert plain(nl4[-1]).endswith('waar de onderscheiding')
assert plain(nxt[0]).startswith('bedoeld is, dat iets')
nl4[-1]=nl4[-1].removesuffix('</p>')+' '+nxt[0].removeprefix('<p>')
nl4+=nxt[1:]
en4=paras(rows[97].select_one('.c-en'))+paras(rows[98].select_one('.c-en'))
# Keep the extracted apparatus separately, rather than mixing it into the
# comparison units. No automatic deduplication or note rewriting.
inline_notes=[]
for ri,r in enumerate(rows):
 for pi,p in enumerate(r.select('.c-en p')):
  if re.match(r'^\[\d+\]:',p.get_text(' ',strip=True)):
   inline_notes.append({'row':ri,'paragraph':pi,'text':p.get_text(' ',strip=True),'html':str(p)})
(OUT/'numbered_note_starts.json').write_text(json.dumps(inline_notes,ensure_ascii=False,indent=2))
(OUT/'original_apparatus.html').write_text('<!doctype html><meta charset="utf-8"><title>Original apparatus — unmodified extraction</title><h1>Original numbered note starts and editorial notes</h1><p>Numbered starts only: continuations may remain outside this extraction. This is not a reconciled notes edition.</p>'+''.join(x['html'] for x in inline_notes)+''.join(str(x) for x in soup.select('.fnlist')))
# Reconstruct Ch I section 1 at its shared section boundary. These joins undo
# export slicing only; the lexical characters are unchanged.
nl1=paras(rows[6].select_one('.c-nl')); n7=paras(rows[7].select_one('.c-nl')); n8=[]
for el in rows[8].select_one('.c-nl').children:
 if getattr(el,'name',None)=='sup':break
 if getattr(el,'name',None)=='p':n8.append(str(el))
nl1[-1]=nl1[-1].removesuffix('</p>')+' '+n7[0].removeprefix('<p>')
nl1+=n7[1:]
nl1[-1]=nl1[-1].removesuffix('</p>')+' '+n8[0].removeprefix('<p>')
nl1+=n8[1:]
en1=paras(rows[6].select_one('.c-en'));e7=paras(rows[7].select_one('.c-en'))
assert plain(en1[-1]).endswith('Yet from the o') and plain(e7[0]).startswith('utset it')
en1[-1]=en1[-1].removesuffix('</p>')+e7[0].removeprefix('<p>')
for el in e7[1:]:
 if re.match(r'^\[\d+\]:',plain(el)):break
 en1.append(el)
assert plain(en1[-1])=='In this first part, I treat the principles.'
assert 'outset' in plain(en1[1])
p3=img(8).crop((0,0,920,565))
units=[{'id':'FW-VII','label':'Foreword — printed p. VII','scope':'Exact printed-page span; sentence continues on p. VIII. English ends “for what”; Dutch ends “voor hetgeen”.','nl':nl0,'en':en0,'images':[(0,img(0))]}, {'id':'I-1','label':'Chapter I §1 — printed pp. 1–3','scope':'Complete shared section. English export split o|utset repaired by concatenation, with note definitions and their continuations kept outside main text. On p. 3, scan cropped before the §2 heading.','nl':nl1,'en':en1,'images':[(6,img(6)),(7,img(7)),(8,p3)]}, {'id':'II-4','label':'Chapter II §4 — printed pp. 92–93','scope':'Complete shared section, grouped across two source pages. No claim of page-by-page or line-by-line equivalence within this unit.','nl':nl4,'en':en4,'images':[(97,img(97)),(98,img(98))]}]
manifest={'source_file':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'scope':'Three verified proof units only; not a full-edition alignment certification','units':[]}
for u in units:
 manifest['units'].append({'id':u['id'],'label':u['label'],'scope':u['scope'],'dutch_paragraphs':u['nl'],'english_paragraphs':u['en'],'status':'manually_checked_shared_span','image_rows':[i for i,_ in u['images']],'image_transform':('Original embedded scans; row 8 excerpt crop [0,0,920,565] in image pixels, inspected visually; other scans unchanged. No resampling, deskew or distortion' if u['id']=='I-1' else 'Original supplied embedded scans; no crop, resampling, deskew or distortion'),'nl_words':sum(len(plain(x).split()) for x in u['nl']),'en_words':sum(len(plain(x).split()) for x in u['en'])})
(OUT/'alignment_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))

W,H=297*72/25.4,210*72/25.4
M=12*72/25.4;G=4*72/25.4;CW=(W-2*M-2*G)/3
TOP=H-M-59;BOTTOM=M+24;CAP=TOP-BOTTOM

def flow(htmls,size):
 style=ParagraphStyle('body',fontName='Georgia',fontSize=size,leading=size*1.25,alignment=TA_JUSTIFY,spaceAfter=size*.4)
 ans=[]
 for text in htmls:
  text=re.sub(r'</?p[^>]*>','',text)
  ans.extend([Paragraph(text,style),Spacer(1,size*.4)])
 return ans

def draw_flow(c,q,x,size):
 y=TOP
 while q:
  f=q[0];ww,hh=f.wrap(CW,y-BOTTOM)
  if hh<=y-BOTTOM+.01:
   f.drawOn(c,x,y-hh);y-=hh;q.pop(0)
  else:
   parts=f.split(CW,y-BOTTOM)
   if not parts:break
   a=parts[0];ww,hh=a.wrap(CW,y-BOTTOM);a.drawOn(c,x,y-hh);y-=hh;q.pop(0);q[:0]=parts[1:]
   break
 return y

results=[]
for key,size in [('A_current_9p5pt',9.5),('B_minus10_8p55pt',8.55),('C_minus15_8p075pt',8.075)]:
 path=OUT/('Kuyper_proof_'+key+'.pdf')
 c=canvas.Canvas(str(path),pagesize=(W,H),pageCompression=1)
 c.setTitle('OpenKuyper corrected-span typography proof '+key)
 c.setAuthor('OpenKuyper')
 page_no=0
 for u in units:
  nq=flow(u['nl'],size);eq=flow(u['en'],size);ix=0;part=0
  while nq or eq or ix<len(u['images']):
   page_no+=1;part+=1
   c.bookmarkPage(u['id']+'-'+str(part))
   if part==1:c.addOutlineEntry(u['label'],u['id']+'-'+str(part),0,False)
   c.setFillColorRGB(.15,.15,.15);c.setFont('GeorgiaBold',13);c.drawString(M,H-M-12,'OpenKuyper · corrected-span typography proof')
   c.setFont('Helvetica',8);c.drawString(M,H-M-27,f'{u["label"]} · unit {u["id"]} · continuation {part} · Georgia {size:g} pt / {size*1.25:g} pt leading')
   c.setFont('Helvetica',7);c.drawString(M,H-M-39,'Proof units only. Main wording unchanged. Original page assignments replaced by the shared source spans identified here.')
   for j,label in enumerate(['Original Dutch facsimile','Dutch transcription','English translation']):
    c.setFont('Helvetica-Bold',8);c.drawString(M+j*(CW+G),TOP+10,label)
   if ix<len(u['images']):
    ri,im=u['images'][ix]; iw,ih=im.size
    dh=CW*ih/iw
    assert dh<CAP, (u['id'],dh,CAP)
    c.drawImage(ImageReader(im),M,TOP-dh,width=CW,height=dh,preserveAspectRatio=True,mask='auto')
    c.setFont('Helvetica',7);c.drawString(M,TOP-dh-11,rows[ri].select_one('.folio').get_text(' ',strip=True)+' · original embedded scan')
    ix+=1
   else:
    c.setFont('Helvetica-Oblique',8);c.drawString(M,TOP-15,'Same source unit — see preceding facsimile page(s).')
   draw_flow(c,nq,M+CW+G,size);draw_flow(c,eq,M+2*(CW+G),size)
   c.setStrokeColorRGB(.75,.75,.75);c.line(M,M+17,W-M,M+17)
   c.setFont('Helvetica',7);c.drawString(M,M+5,'Study proof · Source references are printed-page labels, not PDF page numbers. Original scan quality retained.')
   c.drawRightString(W-M,M+5,str(page_no));c.showPage()
 # Note 1 belongs to the Foreword proof; extract definition and continuation
 # up to the next numbered definition from the supplied snapshot.
 fw='\n'.join(p.get_text(' ',strip=True) for r in rows[:6] for p in r.select('.c-en p'))
 note=fw.split('[1]:',1)[1].split('[2]:',1)[0].strip()
 c.setFont('GeorgiaBold',13);c.drawString(M,H-M-12,'Translator notes — Foreword [1] and Chapter I §1 [1–5]')
 ch1='\n'.join(p.get_text(' ',strip=True) for r in rows[6:8] for p in r.select('.c-en p'))
 for el in rows[8].select_one('.c-en').children:
  if getattr(el,'name',None)=='sup':break
  if getattr(el,'name',None)=='p':ch1+='\n'+el.get_text(' ',strip=True)
 note='Foreword [1]: '+note+'\n\nChapter I §1 [1]: '+ch1.split('[1]:',1)[1]
 sty=ParagraphStyle('note',fontName='Georgia',fontSize=9,leading=12)
 p=Paragraph(escape(note).replace('\n','<br/>'),sty);ww,hh=p.wrap(W-2*M,H-2*M-50);assert hh<H-2*M-50;p.drawOn(c,M,H-M-38-hh)
 c.setFont('Helvetica',8);c.drawString(M,M,'Note wording preserved from supplied HTML. Other editorial apparatus is archived separately in the proof package.')
 c.showPage();c.save()
 d=fitz.open(path)
 # Verify body text sequence per column after removing only whitespace and
 # generated soft hyphens. Punctuation and all lexical characters preserved.
 extracted={'nl':'','en':''}
 for page in d[:-1]:
  for lang,j in [('nl',1),('en',2)]:
   extracted[lang]+=page.get_text(clip=fitz.Rect(M+j*(CW+G)-.1,H-TOP-.1,M+j*(CW+G)+CW+.1,H-BOTTOM+.1),sort=True)
 norm=lambda x:re.sub(r'\s+','',x).replace('\xad','')
 for lang in ['nl','en']:
  expected=''.join(plain(p) for u in units for p in u[lang])
  assert norm(expected)==norm(extracted[lang]),('PDF body mismatch',key,lang)
 for i,p in enumerate(d):
  p.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(OUT/(key+f'_page{i+1:02}.png'))
 results.append({'variant':key,'font':'Georgia, embedded TrueType','size_pt':size,'leading_pt':size*1.25,'pages':len(d),'text_coverage':'PASS exact lexical/punctuation preservation after whitespace-only normalization','pdf':path.name})
(OUT/'proof_metrics.json').write_text(json.dumps({'page_mm':[297,210],'margins_mm':12,'gutter_mm':4,'column_mm':CW*25.4/72,'variants':results},indent=2))
print(json.dumps(results,indent=2))
