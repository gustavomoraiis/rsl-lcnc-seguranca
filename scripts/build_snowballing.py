import json,re,difflib,pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

refs=pd.read_csv('refs_all.csv',keep_default_na=False,dtype=str)
meta=json.load(open('doi_meta.json'))
csv=pd.read_csv('../search/ieee_export_2026-11-05_204_registros.csv')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
csv_t=[norm(str(t)) for t in csv['Document Title']]; csv_d=set(str(d).lower() for d in csv['DOI'])
def in204(doi,title):
    if doi and doi in csv_d: return True
    t=norm(title)
    if len(t)<15: return False
    return max(difflib.SequenceMatcher(None,t[:120],c[:120]).ratio() for c in csv_t)>0.85
rows=[]
for r in refs.itertuples():
    m=meta.get(r.doi,{}) if r.doi else {}
    if m and 'error' not in m: title,cont,yr,typ,src=m['title'],m['container'],m['year'],m['type'],'Crossref'
    else: title,cont,yr,typ,src=r.text,'',(int(r.year) if r.year else None),'','Texto da referência'
    rows.append([r.seed,int(r.n),r.doi,yr,title,cont,typ,src,'Sim' if in204(r.doi,title) else 'Não'])

cand=pd.read_csv('cand_classified.csv',keep_default_na=False)
cand['title']=cand.title.str.replace(r'\s+Iscte-iul\.pt$','',regex=True).str.replace(r'^Martins\s+','',regex=True)
ctx={
 'Dealing Effectively':'IEEE-109: "“shadow IT” emerges when employees ... adopt unauthorized tools ... This can lead to technical debt, especially when non-developers build applications without proper governance [13], [14]."',
 'Towards a Governance':'IEEE-090: "The model argued that effective governance principles were necessary to govern the end-user computing and allow innovation [7]."',
 'Establishing a Low-Code':'IEEE-090: "A study of 24 organizations has found that there must be a strategic system that could allow the non-technical employees to develop secure and compliant digital solutions [13]."',
 'Governance and Integration':'IEEE-090: "Access control, lifecycle management, and IT to business collaboration governance framework are essential in providing the secure, compliance, and scalable development [5]."',
 'Empowering Citizen':'IEEE-090: "In the absence of effective control, it may give rise to the shadow IT, poor quality of software and insecurity [16]."',
 'Strategic Risk':'RSL2025: "... suitable security frameworks that are tailored to the specific LCDP vulnerabilities that are not suitably covered by the generic security practices [4]."',
 'You are doing it wrong':'RSL2025: a Tabela II atribui XSS e CSRF à ref. [9]. IEEE-108: a ref. [16] da lista não bate com o corpo do texto, que atribui [16] a Rokis e Kirikova.',
}
def getctx(t):
    for k,v in ctx.items():
        if k.lower() in t.lower(): return v
    return ''
cand['ctx']=cand.title.apply(getctx)
order={'Ler texto completo':0,'Verificar resumo':1,'Fonte de snowballing (estudo secundário)':2,'Excluir':3}
cand['o']=cand.status.map(order); cand['p']=cand.prio.replace('',"Z")
cand=cand.sort_values(['o','p','year'],ascending=[True,True,False]).reset_index(drop=True)

seeds=[('IEEE-013','Accelerating Enterprise Application Development Through AI-Enhanced Low-Code Platforms (Oracle APEX)','Incluído na triagem 2','10.1109/SoutheastCon63549.2026.11476427'),
('IEEE-031','DevSecOps for Secure and Scalable Citizen Development','Incluído na triagem 2','10.1109/MS.2025.3640399'),
('IEEE-040','Low-Code and No-Code Platforms for Linux System Administration: A SWOT Analysis','Incluído na triagem 2','10.1109/ACDSA67686.2026.11467789'),
('IEEE-090','Extending Microsoft Power Platform with Responsible AI','Incluído na triagem 2','10.1109/ASIANCON66527.2025.11281047'),
('IEEE-109','Microservices-Driven Automation in Full-Stack Development (FSMicroGenerator)','Incluído na triagem 2','10.1109/ACCESS.2025.3589285'),
('IEEE-178','Practitioners’ Perceptions on the Adoption of Low Code Development Platforms','Incluído na triagem 2','10.1109/ACCESS.2023.3258539'),
('IEEE-183','Research on State Data Mining Technology of Primary and Distribution Collaborative Grid Based on Low Code Credibility','Incluído na triagem 2','10.1109/ICNC-FSKD59587.2023.10280886'),
('IEEE-186','Assessing the Quality of Low-Code and Model-Driven Engineering Platforms for Engineering IoT Systems','Incluído na triagem 2','10.1109/QRS57517.2022.00065'),
('IEEE-194','Dynamic Scanning Desensitization of Sensitive Data Based on Low Code Modeling Language Technology','Incluído na triagem 2','10.1109/ICKECS56523.2022.10059731'),
('IEEE-193','Drivers and Inhibitors of Low Code Development Platform Adoption','Estudo secundário (CE2), fonte de snowballing','10.1109/CBI54897.2022.00028'),
('IEEE-108','Low-Code/No-Code Platforms: Impact and Concerns','Estudo secundário (CE2), fonte de snowballing','10.1109/ITIKD63574.2025.11004663'),
('RSL2025','Assessing Security Risks in Low-Code Development Platforms: A Systematic Literature Review','RSL de 2025 (ICATC 2024), fonte de snowballing','10.1109/ICATC64549.2024.11025368')]

F='Arial'
hfill=PatternFill('solid',fgColor='1F3864'); hfont=Font(name=F,bold=True,color='FFFFFF',size=10)
body=Font(name=F,size=10); thin=Side(style='thin',color='BFBFBF'); bd=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical='top')
def header(ws,row,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row=row,column=i,value=c); x.font=hfont; x.fill=hfill; x.alignment=Alignment(wrap_text=True,vertical='center'); x.border=bd
def widths(ws,w):
    for i,v in enumerate(w,1): ws.column_dimensions[L(i)].width=v

wb=Workbook()
# ---- Referências
wr=wb.active; wr.title='Referências'
header(wr,1,['Semente','Nº na lista','DOI','Ano','Título ou texto da referência','Veículo','Tipo (Crossref)','Origem dos metadados','Na janela 2022–2026?','Consta nos 204?'])
for i,r in enumerate(rows,2):
    for j,v in enumerate(r[:8],1): wr.cell(row=i,column=j,value=v)
    wr.cell(row=i,column=9,value=f'=IF(D{i}="","Sem ano",IF(AND(D{i}>=2022,D{i}<=2026),"Sim","Não"))')
    wr.cell(row=i,column=10,value=r[8])
    for j in range(1,11):
        c=wr.cell(row=i,column=j); c.font=body; c.alignment=wrap; c.border=bd
nref=len(rows)+1
widths(wr,[11,8,30,7,70,34,16,16,13,11]); wr.freeze_panes='A2'; wr.auto_filter.ref=f'A1:J{nref}'
# ---- Candidatos
wc=wb.create_sheet('Candidatos It1')
cols=['ID','Citado por (sementes)','Nº de sementes','DOI','Ano','Veículo','Título','Decisão preliminar','Critério','Justificativa','Prioridade','Contexto da citação na semente','Decisão após leitura','Revisor']
header(wc,1,cols)
for i,r in enumerate(cand.itertuples(),2):
    vals=[f'SB1-{i-1:03d}',r.seeds,r.n_seeds,r.doi,r.year,r.container,r.title,r.status,r.crit,r.note,r.prio,r.ctx,'','']
    for j,v in enumerate(vals,1):
        c=wc.cell(row=i,column=j,value=v); c.font=body; c.alignment=wrap; c.border=bd
nc=len(cand)+1
widths(wc,[9,16,8,28,6,28,60,22,9,55,9,60,18,10]); wc.freeze_panes='H2'; wc.auto_filter.ref=f'A1:N{nc}'
dv=DataValidation(type='list',formula1='"Ler texto completo,Verificar resumo,Fonte de snowballing (estudo secundário),Excluir,Incluir"',allow_blank=True)
wc.add_data_validation(dv); dv.add(f'M2:M{nc}')
fills={'Ler texto completo':'FFF2CC','Verificar resumo':'FCE4D6','Fonte de snowballing (estudo secundário)':'E2EFDA'}
for i in range(2,nc+1):
    s=wc.cell(row=i,column=8).value
    if s in fills: wc.cell(row=i,column=8).fill=PatternFill('solid',fgColor=fills[s])
# ---- Sementes
ws=wb.create_sheet('Sementes')
header(ws,1,['ID','Estudo','Papel','DOI','Referências na lista','Referências 2022–2026','Fora dos 204 e na janela','Candidatos únicos citados'])
for i,s in enumerate(seeds,2):
    for j,v in enumerate(s,1): ws.cell(row=i,column=j,value=v)
    ws.cell(row=i,column=5,value=f"=COUNTIF('Referências'!$A$2:$A${nref},A{i})")
    ws.cell(row=i,column=6,value=f"=COUNTIFS('Referências'!$A$2:$A${nref},A{i},'Referências'!$I$2:$I${nref},\"Sim\")")
    ws.cell(row=i,column=7,value=f"=COUNTIFS('Referências'!$A$2:$A${nref},A{i},'Referências'!$I$2:$I${nref},\"Sim\",'Referências'!$J$2:$J${nref},\"Não\")")
    ws.cell(row=i,column=8,value=f"=COUNTIF('Candidatos It1'!$B$2:$B${nc},\"*\"&A{i}&\"*\")")
    for j in range(1,9):
        c=ws.cell(row=i,column=j); c.font=body; c.alignment=wrap; c.border=bd
tr=len(seeds)+2
ws.cell(row=tr,column=2,value='Total (uma referência citada por duas sementes conta duas vezes)').font=Font(name=F,bold=True,size=10)
for col in (5,6,7):
    c=ws.cell(row=tr,column=col,value=f'=SUM({L(col)}2:{L(col)}{tr-1})'); c.font=Font(name=F,bold=True,size=10); c.border=bd
widths(ws,[10,70,34,36,12,13,13,13]); ws.freeze_panes='A2'
# ---- Resumo (first sheet)
wm=wb.create_sheet('Resumo',0)
wm['A1']='Snowballing, iteração 1 (backward)'; wm['A1'].font=Font(name=F,bold=True,size=14)
info=[('Sementes','12 documentos: os 9 estudos incluídos na triagem 2, os 2 estudos secundários (IEEE-193 e IEEE-108) e a RSL de 2025.'),
('Fonte das referências','Listas de referências depositadas no Crossref, conferidas com os PDFs. Janela de 2022 a 2026, a mesma da busca.'),
('Regra de parada','O snowballing para quando uma iteração inteira não inclui nenhum estudo novo (protocolo, seção 5.4).'),
('Como ler','"Candidatos It1" traz a decisão preliminar por título e resumo. "Ler texto completo" e "Verificar resumo" dependem de leitura. Preencha a coluna "Decisão após leitura".'),
('Limite','O contexto da citação (parágrafo em que a semente cita o estudo) foi extraído só onde o texto do PDF permitiu. Nos demais, a leitura é manual.')]
for i,(a,b) in enumerate(info,3):
    wm.cell(row=i,column=1,value=a).font=Font(name=F,bold=True,size=10); c=wm.cell(row=i,column=2,value=b); c.font=body; c.alignment=wrap
r0=9
wm.cell(row=r0,column=1,value='Contagens').font=Font(name=F,bold=True,size=11)
lines=[('Referências extraídas',f"=COUNTA('Referências'!$A$2:$A${nref})"),
('Referências de 2022 a 2026',f"=COUNTIF('Referências'!$I$2:$I${nref},\"Sim\")"),
('  das quais já constam nos 204',f"=COUNTIFS('Referências'!$I$2:$I${nref},\"Sim\",'Referências'!$J$2:$J${nref},\"Sim\")"),
('Candidatos únicos fora dos 204',f"=COUNTA('Candidatos It1'!$A$2:$A${nc})"),
('  Ler texto completo',f"=COUNTIF('Candidatos It1'!$H$2:$H${nc},\"Ler texto completo\")"),
('  Verificar resumo',f"=COUNTIF('Candidatos It1'!$H$2:$H${nc},\"Verificar resumo\")"),
('  Fonte de snowballing (estudo secundário)',f"=COUNTIF('Candidatos It1'!$H$2:$H${nc},\"Fonte de snowballing (estudo secundário)\")"),
('  Excluir',f"=COUNTIF('Candidatos It1'!$H$2:$H${nc},\"Excluir\")"),
('Conferência: soma das categorias = candidatos',f"=IF(B{r0+5}+B{r0+6}+B{r0+7}+B{r0+8}=B{r0+4},\"OK\",\"ERRO\")"),
('Candidatos com DOI da IEEE (fora dos 204)',f"=COUNTIFS('Candidatos It1'!$D$2:$D${nc},\"10.1109*\")"),
('  dos quais ainda sem decisão (Verificar resumo)',f"=COUNTIFS('Candidatos It1'!$D$2:$D${nc},\"10.1109*\",'Candidatos It1'!$H$2:$H${nc},\"Verificar resumo\")")]
for i,(a,f) in enumerate(lines,r0+1):
    wm.cell(row=i,column=1,value=a).font=body; c=wm.cell(row=i,column=2,value=f); c.font=Font(name=F,bold=True,size=10); c.alignment=Alignment(horizontal='left')
widths(wm,[48,110])
for r in range(3,8): wm.row_dimensions[r].height=32
wb.save('Snowballing_RSL_LCNC.xlsx')
print('saved',nref-1,'refs',nc-1,'cands')
