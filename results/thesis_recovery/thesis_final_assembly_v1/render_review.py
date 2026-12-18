from pathlib import Path
import json,re,hashlib,collections
import pdfplumber,pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image,ImageOps,ImageDraw
from workflow import P
pdf=P/'latex/build/main.pdf';out=P/'render';out.mkdir(exist_ok=True)
reader=PdfReader(pdf);book=pdfium.PdfDocument(str(pdf));summary=[];text=[];outside=[]
with pdfplumber.open(pdf) as doc:
    for i,page in enumerate(doc.pages):
        words=page.extract_words();s=page.extract_text() or '';text.append(s)
        bad=[w for w in words if w['x0']<10 or w['x1']>page.width-10 or w['top']<10 or w['bottom']>page.height-10]
        if bad:outside.append({'Page':i+1,'Words':bad[:8]})
        summary.append({'Page':i+1,'Width':round(page.width,2),'Height':round(page.height,2),'Words':len(words),'Tables':re.findall(r'Table\s+([A-C1-6]\.\d+)',s),'Figures':re.findall(r'Figure\s+([1-5]\.\d+)',s),'Start':s[:140]})
        image=book[i].render(scale=1.6).to_pil().convert('RGB');image.save(out/f'page-{i+1:03}.png')
        if (i+1)%30==0:print('Rendered and checked',i+1,'pages',flush=True)
(P/'pdf_text.txt').write_text('\n\n\f\n\n'.join(text))
(P/'page_inventory.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
(P/'pdf_geometry_flags.json').write_text(json.dumps(outside,ensure_ascii=False,indent=2)+'\n')
sheetpages=[]
for start in range(0,len(summary),12):
    sheet=Image.new('RGB',(4*322,3*450),'#d9d9d9');draw=ImageDraw.Draw(sheet)
    for j,info in enumerate(summary[start:start+12]):
        im=Image.open(out/f"page-{info['Page']:03}.png");im.thumbnail((306,418));x=(j%4)*322+8;y=(j//4)*450+23
        sheet.paste(im,(x+(306-im.width)//2,y));draw.text((x,y-17),f"Page {info['Page']}",fill='black')
    name=f'review-{start+1:03}-{min(start+12,len(summary)):03}.png';sheet.save(out/name);sheetpages.append(name)
report={'PDF_SHA256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'Pages':len(summary),'Boundary_Flags':outside,'Contact_Sheets':sheetpages,'Low_Text_Pages':[x['Page'] for x in summary if x['Words']<80], 'Landscapes':[x['Page'] for x in summary if x['Width']>x['Height']], 'Layout_Review_Status':'pending visual review'}
(P/'render_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pages':len(summary),'contact_sheets':len(sheetpages),'boundary_flags':len(outside),'landscape_pages':report['Landscapes'],'low_text_pages':report['Low_Text_Pages']}),flush=True)
