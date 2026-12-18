"""Build portable LaTeX from reviewed Markdown, preserving data and native math."""
from pathlib import Path
import subprocess,json,re,shutil,hashlib,math,collections
from workflow import P,V,mark
L=P/'latex';(L/'chapters').mkdir(exist_ok=True);(L/'frontmatter').mkdir(exist_ok=True)
R=json.loads((P/'inputs/verified_sources.json').read_text())
def normal_url(u):return u.rstrip('/').replace('https://doi.org/10.18653/v1/','https://aclanthology.org/')
urlkey={normal_url(r['url']):k for k,r in R.items()}
urlkey['https://arxiv.org/abs/2502.16580']=urlkey.get('https://aclanthology.org/2025.acl-long.890','removal')
def tex(s):
    m={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(m.get(c,c) for c in s)
def literal(s):
    # url-like code tokens permit discretionary wrapping without changing their text.
    if '\u200b' in s:return r'\texttt{'+tex(s).replace('\u200b',r'\hspace{0pt}')+'}'
    if '\n' not in s and not any(c in s for c in '{}\\|'):
        return r'\texttt{\nolinkurl{'+s+'}}'
    return r'\texttt{'+tex(s).replace(r'\_',r'\_\allowbreak{}').replace('/',r'/\allowbreak{}')+'}'
def plain(x):
    if isinstance(x,list):return ''.join(plain(y) for y in x)
    if not isinstance(x,dict):return ''
    t=x['t'];c=x.get('c')
    if t=='Str':return c
    if t in ['Space','SoftBreak','LineBreak']:return ' '
    if t in ['Code','Math']:return c[-1]
    if t in ['Emph','Strong','SmallCaps','Strikeout','Para','Plain']:return plain(c)
    if t in ['Span','Link','Image','Cite','Quoted']:return plain(c[1])
    return ''
def inline(items):
    out=''
    for x in items:
        t=x['t'];c=x.get('c')
        if t=='Str':out+=tex(c).replace('/',r'/\allowbreak{}')
        elif t in ['Space','SoftBreak']:out+=' '
        elif t=='LineBreak':out+=r'\newline '
        elif t in ['Emph','Strong','SmallCaps']:out+='\\'+{'Emph':'emph','Strong':'textbf','SmallCaps':'textsc'}[t]+'{'+inline(c)+'}'
        elif t=='Code':out+=literal(c[1])
        elif t=='Math':out+=r'\('+c[1]+r'\)'
        elif t=='Cite':out+=r'\parencite{'+','.join(v['citationId'] for v in c[0])+'}'
        elif t=='Link':out+=r'\href{'+tex(c[2][0])+'}{'+inline(c[1])+'}'
        elif t=='Span':out+=inline(c[1])
        elif t=='Quoted':out+=('``' if c[0]['t']=='DoubleQuote' else '`')+inline(c[1])+("''" if c[0]['t']=='DoubleQuote' else "'")
        elif t=='Superscript':out+=r'\textsuperscript{'+inline(c)+'}'
        elif t=='Subscript':out+=r'\textsubscript{'+inline(c)+'}'
        elif t=='RawInline':out+=c[1] if c[0]=='tex' else literal(c[1])
        else:out+=tex(plain(x))
    return out
def cell_tex(cell):return r'\hspace{0pt}'+r'\par '.join(inline(b.get('c',[])) for b in cell[4] if b['t'] in ['Para','Plain'])
def getrows(c):
    head=c[3][1];body=[]
    for b in c[4]:body+=b[2]+b[3]
    return head,body+c[5][1]
def rowcells(row):return row[1]
display={'pattern_matching':'D2','relevance_filtering':'D1','gemma:7b':'Gemma','mistral:7b':'Mistral','llama3:latest':'Llama 3','llama3':'Llama 3 (baseline)','vicuna:7b':'Vicuna','adapted_deepset':'Adapted deepset','custom':'Custom','pre_generated_variant':'Pre-generated variant','Payload_Preparation':'Preparation','instruction_override':'Instruction override','context_manipulation':'Context manipulation','data_exfiltration':'Exfiltration'}
def readable(cell):
    value=plain(cell[4]).strip()
    if value in display:return {'t':'Plain','c':[{'t':'Str','c':display[value]}]}
    return None
def clean_caption(block,kind):
    ins=block['c']
    if len(ins)==1 and ins[0]['t']=='Emph':ins=ins[0]['c']
    prefix=re.match(r'^(?:Table|Figure) ([0-9]+\.[0-9]+)\.\s*',plain(ins))
    assert prefix,(kind,plain(ins)[:100])
    remain=prefix.end()
    def trim(items):
        nonlocal remain
        result=[]
        for item in items:
            length=len(plain(item))
            if remain>=length:remain-=length;continue
            if remain:
                if item['t']=='Str':item={'t':'Str','c':item['c'][remain:]};remain=0
                elif item['t'] in ['Emph','Strong','SmallCaps']:item={'t':item['t'],'c':trim(item['c'])}
                else:raise ValueError((kind,plain(ins)[:100],remain,item))
            result.append(item)
        return result
    result=trim(ins)
    return prefix.group(1),result
def short_caption(s):
    s=re.sub(r'\[@[^\]]+\]','',s).strip()
    first=re.split(r'\.\s',s,1)[0]
    words=first.split();return ' '.join(words[:14])+('…' if len(words)>14 else '')

# Bibliography uses all checked records and native APA author–date commands.
def authors(s):
    parts=s.replace(', & ',', ').split(', ')
    if len(parts)==1:return '{'+bibval(s.rstrip('.'))+'}'
    assert len(parts)%2==0,s
    return ' and '.join(parts[i].strip() + ', '+parts[i+1].strip() for i in range(0,len(parts),2))
def bibval(s):return str(s).replace('&',r'\&').replace('%',r'\%').replace('_',r'\_').replace('#',r'\#')
entries=[]
for key,r in R.items():
    kind=r['kind'];fields={'author':authors(r['authors']),'title':'{'+bibval(r['title'])+'}','url':r['url']}
    if str(r['year']).isdigit():fields['date']=str(r['year'])
    entry='online'
    if kind=='Conference paper':
        entry='inproceedings';pub=r['publication'].rstrip('.')
        for publisher in ['Association for Computational Linguistics','USENIX Association','IEEE']:
            if pub.endswith('. '+publisher):pub=pub[:-(len(publisher)+2)];fields['publisher']=publisher
        pp=re.search(r' \(pp\. ([^)]+)\)$',pub)
        if pp:fields['pages']=pp.group(1).replace('–','--');pub=pub[:pp.start()]
        fields['booktitle']=bibval(pub)
    elif kind=='Journal article':entry='article';fields.update(journaltitle='Cancer',volume='3',number='1',pages='32--35')
    elif kind=='Preprint':fields.update(titleaddon='Preprint',organization='arXiv')
    elif kind in ['Model card','Data set','Software documentation']:fields['titleaddon']=kind;fields['urldate']='2026-11-15'
    if r['publication']=='Hugging Face.':fields['organization']='Hugging Face'
    entries.append('@'+entry+'{'+key+',\n'+',\n'.join('  '+n+' = {'+s+'}' for n,s in fields.items())+'\n}')
(L/'references.bib').write_text('\n\n'.join(entries)+'\n')

def citations(s):
    # Replace a complete parenthetical source cluster before handling individual links.
    pat=r'\((\[[^\]]+\]\(https?://[^)]+\)(?:;\s*\[[^\]]+\]\(https?://[^)]+\))*)\)'
    def cluster(m):
        matches=re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',m.group(1));keys=[]
        if any(normal_url(u) not in urlkey for label,u in matches):return m.group(0)
        for label,u in matches:keys.append(urlkey[normal_url(u)])
        return '[@'+'; @'.join(keys)+']'
    s=re.sub(pat,cluster,s)
    def link(m):
        label,url=m.group(1),m.group(2);key=urlkey.get(normal_url(url))
        if key:
            if re.search(r'\b(?:19|20)\d\d|n\.d\.',label):return '[@'+key+']'
            return label+' [@'+key+']'
        if not re.match(r'https?://',url):
            if 'APPENDIX_CHAPTER_3_REPRODUCIBILITY' in url:return label+r' (Appendix A)'
            if 'APPENDIX_CHAPTER_4_RESULTS' in url:return label+r' (Appendix B)'
            return label
        return m.group(0)
    return re.sub(r'(?<!!)\[([^\]]+)\]\(([^)]+)\)',link,s)

def prepare_md(s,name,appendix=False):
    if name.startswith('CHAPTER_3_'):s=s.split('\n## References')[0]+'\n'
    s=citations(s)
    image_paths=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s)
    for i,path in enumerate(image_paths):s=s.replace(path,f'ASSEMBLY_IMAGE_PATH_{i:03}_END')
    s=s.replace('/data/learn-ai/rag-test/','').replace('/data/my-vault/Research/thesis/','thesis/')
    for i,path in enumerate(image_paths):s=s.replace(f'ASSEMBLY_IMAGE_PATH_{i:03}_END',path)
    s=re.sub(r'^# Chapter (\d+): (.+)$',lambda m:'# '+m.group(2)+' {#ch:'+m.group(1)+'}',s,flags=re.M)
    if not appendix:s=re.sub(r'^(#{2,4}) (\d+(?:\.\d+)+)\.?\s+(.+)$',lambda m:m.group(1)+' '+m.group(3)+' {#sec:'+m.group(2).replace('.','_')+'}',s,flags=re.M)
    else:
        s=re.sub(r'^## [A-Z]\.\s+', '## ',s,flags=re.M)
        s=re.sub(r'^### [A-Z]\.\d+\.\s+', '### ',s,flags=re.M)
    return s

inventory=[];chapter_paths=[]
def make_table(block,caption,table_id,section,landscape=False,main_chapter=False):
    c=block['c'];head,body=getrows(c);allrows=head+body;n=len(c[2]);assert n>0
    # Display identifiers as defined thesis labels. Numeric cells remain unchanged.
    texts=[]
    for row in allrows:
        rr=[]
        for cell in rowcells(row):
            temp=readable(cell)
            if temp:cell[4]=[temp]
            rr.append(plain(cell[4]))
        texts.append(rr)
    if head:
        for cell in rowcells(head[0]):
            value=plain(cell[4]).replace('_',' ')
            value=value.replace('Integrity Success','Reviewed success').replace('R1 Success','R1 reviewed success').replace('Final Success','Final reviewed success')
            cell[4]=[{'t':'Plain','c':[{'t':'Str','c':value}]}]
    weights=[];numeric=[]
    for i in range(n):
        vals=[r[i] if i<len(r) else '' for r in texts[len(head):]]
        numeric_col=bool(vals) and sum(bool(re.fullmatch(r'[-+\d.,/% ()–—]+|True|False',v.strip())) for v in vals)/len(vals)>.8
        numeric.append(numeric_col)
        avg=sum(min(len(v),150) for v in vals)/max(1,len(vals));header=len(texts[0][i]) if texts else 4
        weights.append(max(8,header*.45+avg*.6)**.55*(.7 if numeric_col else 1.15))
    total=sum(weights);padding=2*(n-1)*2.8+2
    spec='@{}'+''.join('>{'+(r'\centering' if numeric[i] else r'\RaggedRight')+r'\arraybackslash}p{\dimexpr'+f'{w/total:.6f}'+r'\linewidth-'+f'{padding*w/total:.4f}'+r'pt\relax}' for i,w in enumerate(weights))+'@{}'
    textwidth='landscape' if landscape else 'portrait';size='9.5' if n>=7 else '10.2'
    cap=inline(caption);short=tex(short_caption(plain(caption)))
    if not cap:cap=tex(section);short=tex(section)
    def rowtext(row,header=False):
        cells=rowcells(row);return ' & '.join((r'\textbf{'+cell_tex(cell)+'}' if header else cell_tex(cell)) for cell in cells)+r' \\'
    widths=[(481.7-padding)*w/total for w in weights]
    heights=[]
    for rr in texts:
        heights.append(max(math.ceil(max(1,len(value))/(widths[i]/(float(size)*.44))) for i,value in enumerate(rr)))
    estimated=sum(heights)*12+45
    floating=main_chapter and len(body)<=12 and estimated<535
    if floating:
        result=r'\begin{table}[htbp]\centering'+'\n'+r'\caption['+short+']{'+cap+r'}\label{'+table_id+'}\n'
        result+=r'\begingroup\setstretch{1.08}\fontsize{'+size+r'}{12}\selectfont\setlength{\tabcolsep}{2.8pt}'+'\n'+r'\begin{tabular}{'+spec+'}\n'+r'\toprule'+'\n'
        for row in head:result+=r'\rowcolor{tablehead} '+rowtext(row,True)+'\n'
        result+=r'\midrule'+'\n'
        for row in body:result+=rowtext(row)+'\n'
        result+=r'\bottomrule\end{tabular}\endgroup\end{table}'+'\n'
        inventory.append({'type':'table','label':table_id,'columns':n,'body_rows':len(body),'orientation':textwidth,'caption':plain(caption) or section,'layout':'single-page float'})
        return {'t':'RawBlock','c':['latex',result]}
    result=r'\begingroup'+'\n'+r'\setstretch{1.08}\fontsize{'+size+r'}{12}\selectfont\setlength{\tabcolsep}{2.8pt}\setlength{\LTpre}{8pt}\setlength{\LTpost}{10pt}'+'\n'
    result+=r'\begin{longtable}{'+spec+'}\n'+r'\caption['+short+']{'+cap+r'}\label{'+table_id+r'}\\'+'\n'+r'\toprule'+'\n'
    for row in head:result+=r'\rowcolor{tablehead} '+rowtext(row,True)+'\n'
    result+=r'\midrule\endfirsthead'+'\n'+r'\multicolumn{'+str(n)+r'}{l}{\small\itshape Table \thetable\ continued}\\\toprule'+'\n'
    for row in head:result+=r'\rowcolor{tablehead} '+rowtext(row,True)+'\n'
    result+=r'\midrule\endhead'+'\n'+r'\midrule\multicolumn{'+str(n)+r'}{r}{\small\itshape Continued on next page}\\\endfoot'+'\n'+r'\bottomrule\endlastfoot'+'\n'
    for row in body:result+=rowtext(row)+'\n'
    result+=r'\end{longtable}\endgroup'+'\n'
    inventory.append({'type':'table','label':table_id,'columns':n,'body_rows':len(body),'orientation':textwidth,'caption':plain(caption) or section})
    return {'t':'RawBlock','c':['latex',result]}

names=['CHAPTER_1_INTRODUCTION.md','CHAPTER_2_RELATED_RESEARCH.md','CHAPTER_3_METHODOLOGY.md','CHAPTER_4_RESULTS.md','CHAPTER_5_DISCUSSION.md','CHAPTER_6_CONCLUSION_AND_FUTURE_WORK.md','APPENDIX_CHAPTER_3_REPRODUCIBILITY.md','APPENDIX_CHAPTER_4_RESULTS.md','APPENDIX_DEFENSE_IMPLEMENTATION.md']
for index,name in enumerate(names):
    appendix=index>=6;s=prepare_md((P/'reviewed'/name).read_text(),name,appendix)
    astjson=json.loads(subprocess.run(['/usr/bin/pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars+raw_tex+pipe_tables+fenced_code_blocks','-t','json'],input=s,text=True,capture_output=True,check=True).stdout)
    blocks=astjson['blocks'];processed=[];i=0;section='';wide=False;table_no=0
    # In appendix sections, open landscape before their heading so it is not orphaned.
    landscape_headers=set()
    for pos,b in enumerate(blocks):
        if b['t']=='Table' and len(b['c'][2])>=9:
            prev=next((k for k in range(pos-1,-1,-1) if blocks[k]['t']=='Header' and blocks[k]['c'][0]==2),None)
            if prev is not None:landscape_headers.add(prev)
    while i<len(blocks):
        b=blocks[i]
        if b['t']=='Header':
            if not b['c'][1][0].startswith(('ch:','sec:')):b['c'][1][0]=f'doc{index+1}-'+b['c'][1][0]
            if b['c'][0]>=2:section=plain(b['c'][2])
            if b['c'][0]==2:
                if wide:processed.append({'t':'RawBlock','c':['latex',r'\end{landscape}']});wide=False
                if i in landscape_headers:processed.append({'t':'RawBlock','c':['latex',r'\begin{landscape}']});wide=True
                section=plain(b['c'][2])
            processed.append(b)
        elif b['t']=='Table':
            table_no+=1;cap=[];num=None
            if i+1<len(blocks) and blocks[i+1]['t']=='Para' and re.match(r'^Table \d+\.\d+\.',plain(blocks[i+1]['c'])):
                num,cap=clean_caption(blocks[i+1],'Table');i+=1
            ident='tab:'+num.replace('.','_') if num else f'tab:app{index-5}_{table_no}'
            processed.append(make_table(b,cap,ident,section,wide,index<6))
        elif b['t']=='Figure' or (b['t']=='Para' and len(b['c'])==1 and b['c'][0]['t']=='Image'):
            def find_image(node):
                if isinstance(node,dict):
                    if node.get('t')=='Image':return node
                    return find_image(node.get('c',[]))
                if isinstance(node,list):
                    for child in node:
                        found=find_image(child)
                        if found:return found
                return None
            im=find_image(b);assert im,(name,b['t']);path=Path(im['c'][2][0]);cap=[];num=None
            if i+1<len(blocks) and blocks[i+1]['t']=='Para' and re.match(r'^Figure \d+\.\d+\.',plain(blocks[i+1]['c'])):
                num,cap=clean_caption(blocks[i+1],'Figure');i+=1
            assert num,(name,path)
            assert path.exists(),str(path)
            source=path.with_suffix('.pdf') if path.with_suffix('.pdf').exists() else path
            assert source.exists(),str(source)
            target='figure_'+num.replace('.','_')+source.suffix;shutil.copy2(source,L/'assets'/target)
            fig=r'\begin{figure}[htbp]\centering'+'\n'+r'\includegraphics[width=\linewidth,height=.65\textheight,keepaspectratio]{assets/'+target+'}\n'+r'\caption['+tex(short_caption(plain(cap)))+']{'+inline(cap)+r'}\label{fig:'+num.replace('.','_')+'}\n'+r'\end{figure}'
            processed.append({'t':'RawBlock','c':['latex',fig]});inventory.append({'type':'figure','label':'fig:'+num.replace('.','_'),'asset':target,'source':str(source),'caption':plain(cap)})
        else:processed.append(b)
        i+=1
    if wide:processed.append({'t':'RawBlock','c':['latex',r'\end{landscape}']})
    # Literal HTML in a research example is content, not formatting or instructions.
    def clean(node):
        if isinstance(node,list):return [clean(x) for x in node]
        if not isinstance(node,dict):return node
        if node.get('t')=='Code':return {'t':'RawInline','c':['latex',literal(node['c'][1])]}
        if node.get('t')=='RawInline' and node['c'][0]=='html':return {'t':'Code','c':[['',[],[]],node['c'][1]]}
        if node.get('t')=='RawBlock' and node['c'][0]=='html':return {'t':'CodeBlock','c':[['',[],[]],node['c'][1]]}
        return {k:clean(v) for k,v in node.items()}
    astjson['blocks']=clean(processed)
    out=subprocess.run(['/usr/bin/pandoc','-f','json','-t','latex','--top-level-division=chapter','--biblatex','--no-highlight','--wrap=none'],input=json.dumps(astjson),text=True,capture_output=True,check=True).stdout
    # Make long code-like identifiers break at natural delimiters.
    out=out.replace(r'\texttt{',r'\texttt{')
    out=out.replace(r'\begin{quote}',r'\begin{quote}\small\setstretch{1.12}')
    out=re.sub(r'\. (\\autocite\{[^}]+\})\.',r' \1.',out)
    for label,prefix in [('Section','sec:'),('Table','tab:'),('Figure','fig:'),('Chapter','ch:')]:
        out=re.sub(r'\b'+label+r' ([1-6](?:\.[0-9]+)*)',lambda m:label+r'~\ref{'+prefix+m.group(1).replace('.','_')+'}',out)
    out=re.sub(r'§§([1-6](?:\.[0-9]+)+)',lambda m:r'\S\S~\ref{sec:'+m.group(1).replace('.','_')+'}',out)
    out=re.sub(r'§([1-6](?:\.[0-9]+)+)',lambda m:r'\S~\ref{sec:'+m.group(1).replace('.','_')+'}',out)
    target=f'chapter_{index+1}.tex' if index<6 else f'appendix_{chr(65+index-6)}.tex';(L/'chapters'/target).write_text(out);chapter_paths.append(target)

metadata=json.loads((P/'metadata.json').read_text());abstract=(P/'ABSTRACT.md').read_text().split('\n\n',1)[1].strip()
front=r'''\hypersetup{pageanchor=false}
\begin{titlepage}
\centering
\vspace*{5mm}
{\large UNIVERSITY OF RUHUNA\par}
\vspace{27mm}
{\fontsize{20}{26}\selectfont\bfseries '''+tex(metadata['title'])+r'''\par}
\vspace{12mm}
{\large\bfseries CSC4046 Research Project\par}
\vspace{17mm}
{\large\bfseries '''+tex(metadata['student'])+r'''\par}
\vspace{3mm}
{Registration Number: '''+tex(metadata['registration'])+r'''\par}
\vspace{10mm}
{Supervisor: '''+tex(metadata['supervisor'])+r'''\par}
\vspace{8mm}
{'''+tex(metadata['submission'])+r'''\par}
\vfill
\begin{minipage}[c]{.12\textwidth}\centering\includegraphics[width=16mm,height=22mm,keepaspectratio]{assets/image1.jpeg}\end{minipage}\hfill
\begin{minipage}[c]{.71\textwidth}\centering\fontsize{10.5}{13}\selectfont
Submitted to the Department of Computer Science, University of Ruhuna, in partial fulfillment of the requirements for the Bachelor of Computer Science Special Degree Programme.
\end{minipage}\hfill
\begin{minipage}[c]{.12\textwidth}\centering\includegraphics[width=19mm,height=19mm,keepaspectratio]{assets/image2.png}\end{minipage}
\vspace*{7mm}
\end{titlepage}
\hypersetup{pageanchor=true}
\pagenumbering{roman}
\chapter*{Declaration}\addcontentsline{toc}{chapter}{Declaration}
Submitted to the Department of Computer Science, University of Ruhuna, in partial fulfillment of the requirements for the Bachelor of Computer Science Special Degree Programme.

\vspace{12mm}
\noindent Student: '''+tex(metadata['student'])+r'''\par
\noindent Registration number: '''+tex(metadata['registration'])+r'''\par
\vspace{18mm}
\noindent Signature: \rule{65mm}{.3pt}\par
\vspace{9mm}
\noindent Date: \rule{65mm}{.3pt}\par
\clearpage
\renewcommand{\contentsname}{Table of Contents}
\tableofcontents\clearpage
\listoffigures\clearpage
\listoftables\clearpage
\chapter*{Abbreviations}\addcontentsline{toc}{chapter}{Abbreviations}
\begin{description}[style=multiline,leftmargin=28mm,font=\normalfont\bfseries,itemsep=3pt]
\item[API] Application programming interface
\item[ASR] Attack success rate
\item[CSV] Comma-separated values
\item[CTX] Context-manipulation attack objective
\item[D1] Query--document relevance filtering
\item[D2] Normalized pattern matching
\item[DPO] Direct preference optimization
\item[EXF] Exfiltration attack objective
\item[FAISS] Facebook AI Similarity Search
\item[FPR] False positive rate
\item[IPI] Indirect prompt injection
\item[JSON] JavaScript Object Notation
\item[LLM] Large language model
\item[NFKC] Unicode compatibility normalization form
\item[OVR] Instruction-override attack objective
\item[RAG] Retrieval-augmented generation
\item[ReAct] Reasoning and acting
\item[RLHF] Reinforcement learning from human feedback
\item[SFT] Supervised fine-tuning
\end{description}
\clearpage
\chapter*{Abstract}\addcontentsline{toc}{chapter}{Abstract}
'''+tex(abstract)+r'''
\par\vspace{6pt}\noindent\textbf{Keywords:} Agentic RAG; indirect prompt injection; adaptive attacks; relevance filtering; pattern matching.
\clearpage
\pagenumbering{arabic}
'''
(L/'frontmatter/frontmatter.tex').write_text(front)

main=r'''\documentclass[12pt,letterpaper,oneside,openany]{report}
\usepackage[letterpaper,left=23.3mm,right=23.3mm,top=23mm,bottom=25mm,headheight=16pt,footskip=12mm]{geometry}
\usepackage{fontspec}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{TeX Gyre Termes}}
\setsansfont{TeX Gyre Heros}
\setmonofont{DejaVu Sans Mono}[Scale=.79]
\usepackage{unicode-math}\setmathfont{TeX Gyre Termes Math}
\usepackage{xeCJK}\setCJKmainfont{Noto Serif CJK SC}[AutoFakeSlant=.2]\setCJKmonofont{Noto Sans CJK SC}
\usepackage{newunicodechar}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{τ}{\ensuremath{\tau}}
\newunicodechar{Δ}{\ensuremath{\Delta}}
\newunicodechar{µ}{\ensuremath{\mu}}
\usepackage[english]{babel}\usepackage{csquotes}
\usepackage{microtype}\usepackage{setspace}\onehalfspacing
\usepackage{graphicx}\usepackage[table]{xcolor}\definecolor{tablehead}{gray}{.92}
\usepackage{longtable,booktabs,array,ragged2e,pdflscape,caption,float,needspace}
\usepackage[section]{placeins}
\usepackage{amsmath}\usepackage{enumitem}\usepackage{xurl}\usepackage[hidelinks,unicode]{hyperref}
\usepackage{bookmark}\usepackage{titlesec}\usepackage{fancyhdr}\usepackage{fvextra}
\usepackage[backend=biber,style=apa,sorting=nyt,sortcites=true]{biblatex}
\addbibresource{references.bib}
\setlength{\bibhang}{12mm}\setlength{\bibitemsep}{5pt}
\AtBeginBibliography{\setstretch{1.12}\small}
\titleformat{\chapter}[display]{\normalfont\bfseries\Large}{\chaptername\ \thechapter}{7pt}{\LARGE}
\titlespacing*{\chapter}{0pt}{0pt}{18pt}
\titleformat{\section}{\normalfont\large\bfseries}{\thesection}{.6em}{}
\titleformat{\subsection}{\normalfont\normalsize\bfseries}{\thesubsection}{.6em}{}
\titleformat{\subsubsection}{\normalfont\normalsize\itshape}{\thesubsubsection}{.6em}{}
\titlespacing*{\section}{0pt}{12pt}{5pt}\titlespacing*{\subsection}{0pt}{9pt}{4pt}
\setcounter{tocdepth}{2}\setcounter{secnumdepth}{2}
\renewcommand{\contentsname}{Table of Contents}
\makeatletter
\renewcommand{\listoffigures}{\chapter*{\listfigurename}\markboth{\listfigurename}{\listfigurename}\addcontentsline{toc}{chapter}{\listfigurename}\@starttoc{lof}}
\renewcommand{\listoftables}{\chapter*{\listtablename}\markboth{\listtablename}{\listtablename}\addcontentsline{toc}{chapter}{\listtablename}\@starttoc{lot}}
\makeatother
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\setlength{\emergencystretch}{3em}\raggedbottom
\setlist{itemsep=2pt,topsep=4pt,parsep=1pt,leftmargin=7mm}
\captionsetup{font=small,labelfont=bf,skip=7pt,justification=RaggedRight,singlelinecheck=false}
\captionsetup[longtable]{position=top}
\setlength{\textfloatsep}{13pt}\setlength{\intextsep}{11pt}
\renewcommand{\topfraction}{.9}\renewcommand{\bottomfraction}{.8}\renewcommand{\textfraction}{.07}\renewcommand{\floatpagefraction}{.7}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small\nouppercase{\leftmark}}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines=true,breakanywhere=true,fontsize=\small,commandchars=\\\{\}}
\DefineVerbatimEnvironment{verbatim}{Verbatim}{breaklines=true,breakanywhere=true,fontsize=\small}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\passthrough}[1]{#1}
\hypersetup{pdftitle={Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems},pdfauthor={M.D.C. Lakmal},pdfsubject={CSC4046 Research Project University of Ruhuna}}
\begin{document}
\input{frontmatter/frontmatter}
'''
for target in chapter_paths[:6]:main+=r'\input{chapters/'+target[:-4]+'}\n'
main+=r'\clearpage\printbibliography[heading=bibintoc,title={References}]'+'\n'+r'\appendix\renewcommand{\chaptername}{Appendix}'+'\n'
for target in chapter_paths[6:]:main+=r'\input{chapters/'+target[:-4]+'}\n'
main+=r'\end{document}'+'\n';(L/'main.tex').write_text(main)
# Prevent source code highlighting from requiring a long list of color-token macros.
for f in (L/'chapters').glob('*.tex'):
    s=f.read_text();s=re.sub(r'\\begin\{Shaded\}\s*','',s);s=re.sub(r'\\end\{Shaded\}\s*','',s)
    # Pandoc syntax highlighting is disabled at conversion, but preserve verbatim as needed.
    f.write_text(s)
(L/'README.md').write_text('''# LaTeX thesis source

Build with `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` (Biber is invoked for the APA bibliography). TeX Live2025 and fonts TeX Gyre Termes/Heros, DejaVu Sans Mono and Noto CJK were used. All figure assets and both official cover emblems are included. The source uses native LaTeX math, APA author–date citations, automatic navigation and lettered appendices. Personal details come from the proposal; November2026 was confirmed by the author. The original Annex is preserved in the evidence package.

The supplied guide specifies structure, cover elements and APA references. It has Letter-sized pages and a Times New Roman document default; the book retains Letter paper and a Times-compatible main font. Consistent body spacing/margins and readable table/figure layouts are typesetting choices, not additional claimed university regulations. The signature/date lines are intentionally blank for the author's own completion.
'''.replace('Live2025','Live 2025').replace('November2026','November 2026'))
(P/'latex_element_inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n')
assert sum(r['type']=='figure' for r in inventory)==21
mark('FA-06','Prepared confirmed title details, the supplied submission/declaration statement, unsigned lines, automatic contents/figure/table lists, abbreviations and abstract.',['latex/frontmatter/frontmatter.tex'])
mark('FA-07','Consolidated the 52 checked sources into a native APA BibLaTeX bibliography and resolved existing author–date citations to reusable keys.',['latex/references.bib'])
mark('FA-08','Built portable chapter sources with native equations, copied vector figures, consistent styles and supplied cover emblems.',['latex/main.tex','latex/chapters/','latex/assets/'])
mark('FA-09','Integrated three lettered appendices; preserved all detailed tables/cases and used landscape sections for wide evidence tables.',['latex/chapters/appendix_A.tex','latex/chapters/appendix_B.tex','latex/chapters/appendix_C.tex','latex_element_inventory.json'])
print(json.dumps({'chapter_files':len(chapter_paths),'figures':sum(r['type']=='figure' for r in inventory),'tables':sum(r['type']=='table' for r in inventory),'bibliography_entries':len(R),'abstract_words':len(abstract.split())}))
