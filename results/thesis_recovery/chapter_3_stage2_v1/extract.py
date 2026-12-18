import subprocess as sp
from pypdf import PdfReader,PdfWriter
from PIL import Image
from pathlib import Path
f=Path('latex/reviewbuild/main.pdf')
pages=sp.check_output(['pdftotext',str(f),'-']).decode().split('\f')
a=next(i for i,t in enumerate(pages) if  ' '.join(t.split()).startswith('Chapter 3 Methodology'))
b=next(i for i,t in enumerate(pages) if  ' '.join(t.split()).startswith('Chapter 4 Results'))
print(a,b)
w=PdfWriter()
w.append(PdfReader(f),pages=(a,b),import_outline=False)
w.add_metadata({'/Title':'Chapter 3 — Methodology','/Author':'M.D.C. Lakmal'})
name='Chapter_3_Methodology_Review.pdf'
w.write(name)
assert '??' not in ''.join(pages[a:b])
sp.run(['pdftoppm','-scale-to','260','-png',name,'/tmp/ch3rp'],check=True)
for start in range(0,b-a,15):
 sheet=Image.new('RGB',(1050,795),'white')
 for i in range(start,min(start+15,b-a)):
  sheet.paste(Image.open('/tmp/ch3rp-%02d.png'%(i+1)),((i-start)%5*210,(i-start)//5*265))
 sheet.save('/tmp/ch3sheet%d.png'%start)
