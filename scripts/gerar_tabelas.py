# Gera as tabelas LaTeX do artigo a partir de Extracao_QA_RSL_LCNC.xlsx (única fonte dos números).
import openpyxl, sys, os
src=sys.argv[1] if len(sys.argv)>1 else 'Extracao_QA_RSL_LCNC.xlsx'
out=sys.argv[2] if len(sys.argv)>2 else 'artigo/tabelas'
os.makedirs(out,exist_ok=True)
wb=openpyxl.load_workbook(src,data_only=True)
key={'IEEE-013':'kothapalli2026','IEEE-031':'wepper2025','IEEE-040':'horsky2026','IEEE-090':'piridi2025','IEEE-109':'khalfaoui2025',
     'IEEE-178':'kass2023','IEEE-183':'cui2023','IEEE-186':'ihirwe2022','IEEE-194':'huang2022','SB1-002':'lourenco2023'}
def esc(s): return str(s).replace('&','\\&').replace('%','\\%').replace('_','\\_').replace('#','\\#')
est=wb['Estudos']; qa=wb['QA']
rows=[[c.value for c in r] for r in est.iter_rows(min_row=2,max_row=11)]
nota={r[0].value:r[10].value for r in qa.iter_rows(min_row=2,max_row=11)}
peso={r[0].value:r[11].value for r in qa.iter_rows(min_row=2,max_row=11)}
fmt=lambda x: f'{x:.2f}'.replace('.',',')
# tabela de estudos
L=['\\begin{tabular}{@{}p{2.6cm}cp{2.7cm}cp{3.2cm}cc@{}}','\\toprule',
   'Estudo & Ano & Tipo & Nível & Plataforma & Citizen & QA (peso)\\\\','\\midrule']
for r in sorted(rows,key=lambda r:(r[2],r[0])):
    sid=r[0]
    L.append(f'\\citeauthor{{{key[sid]}}}~\\cite{{{key[sid]}}} & {r[2]} & {esc(r[5])} & {r[6]} & {esc(r[7])} & {esc(r[9])} & {fmt(nota[sid])} ({esc(peso[sid]).lower()})\\\\')
L+=['\\bottomrule','\\end{tabular}']
open(f'{out}/estudos.tex','w').write('\n'.join(L))
# matrizes
def matrix_table(sheet,ncat,fname,third,cols_extra=None,codeM='M'):
    ws=wb[sheet]
    heads=[ws.cell(1,3+j).value for j in range(ncat)]
    base=13  # linha das contagens (N+3)
    L=[]
    for j in range(ncat):
        code,name=heads[j].split(' ',1)
        cites=[key[ws.cell(i,1).value] for i in range(2,12) if ws.cell(i,3+j).value]
        cnt=[ws.cell(base+q,3+j).value for q in range(4)]
        extra=third(j) if third else ''
        L.append((code,name,extra,cnt,cites))
    return L
# riscos
ws=wb['Riscos_RQ1']
maprows={ws.cell(23+i,1).value:(ws.cell(23+i,3).value,ws.cell(23+i,4).value) for i in range(0,12)}
# localizar bloco de enquadramento
cwe={}
for r in range(1,40):
    if ws.cell(r,1).value in [f'R{k}' for k in range(1,11)] and ws.cell(r,3).value is not None and ws.cell(r,2).value and not str(ws.cell(r,3).value).startswith(('M','P','A')) :
        cwe[ws.cell(r,1).value]=(ws.cell(r,3).value,ws.cell(r,4).value)
data=matrix_table('Riscos_RQ1',10,'riscos',None)
L=['\\begin{tabular}{@{}p{3.7cm}p{1.9cm}ccccp{4.2cm}@{}}','\\toprule',
   'Categoria de risco & CWE / OWASP & Todos & Med. & $\\geq$0,50 & $\\geq$0,75 & Estudos\\\\','\\midrule']
for code,name,_,cnt,cites in data:
    c,o=cwe.get(code,('',''))
    ref=f'{esc(c)}; {esc(o)}' if o and o!='—' else esc(c)
    L.append(f'{code}. {esc(name)} & {ref} & {cnt[0]} & {cnt[1]} & {cnt[2]} & {cnt[3]} & \\cite{{{",".join(cites)}}}\\\\')
L+=['\\bottomrule','\\end{tabular}']
open(f'{out}/riscos.tex','w').write('\n'.join(L))
# fatores
data=matrix_table('Fatores_RQ2',6,'fatores',None)
grupo={'F1':'Plataforma','F2':'Plataforma','F3':'Desenvolvedor','F4':'Organização','F5':'Organização','F6':'Organização'}
L=['\\begin{tabular}{@{}p{5.6cm}ccccp{4.2cm}@{}}','\\toprule','Fator & Todos & Med. & $\\geq$0,50 & $\\geq$0,75 & Estudos\\\\','\\midrule']
for code,name,_,cnt,cites in data:
    nm=name.split(': ',1)[1] if ': ' in name else name
    L.append(f'{grupo[code]}: {esc(nm)} & {cnt[0]} & {cnt[1]} & {cnt[2]} & {cnt[3]} & \\cite{{{",".join(cites)}}}\\\\')
L+=['\\bottomrule','\\end{tabular}']
open(f'{out}/fatores.tex','w').write('\n'.join(L))
# mitigações
data=matrix_table('Mitigacoes_RQ3',8,'mit',None)
L=['\\begin{tabular}{@{}p{5.6cm}ccccp{4.2cm}@{}}','\\toprule','Estratégia & Todos & Aval. & $\\geq$0,50 & $\\geq$0,75 & Estudos\\\\','\\midrule']
for code,name,_,cnt,cites in data:
    L.append(f'{code}. {esc(name)} & {cnt[0]} & {cnt[1]} & {cnt[2]} & {cnt[3]} & \\cite{{{",".join(cites)}}}\\\\')
L+=['\\bottomrule','\\end{tabular}']
open(f'{out}/mitigacoes.tex','w').write('\n'.join(L))
# QA
L=['\\begin{tabular}{@{}p{3.3cm}ccccccccc@{}}','\\toprule','Estudo & Q1 & Q2 & Q3 & Q4 & Q5 & Q6 & Q7 & Nota & Peso\\\\','\\midrule']
for r in sorted(rows,key=lambda r:(r[2],r[0])):
    sid=r[0]
    qrow=[c.value for c in next(x for x in qa.iter_rows(min_row=2,max_row=11) if x[0].value==sid)][1:8]
    cells=['NA' if v=='NA' else fmt(v).replace(',0','').replace('1,0','1') for v in qrow]
    cells=['NA' if v=='NA' else ({1:'1',0.5:'0,5',0:'0'}[v]) for v in qrow]
    L.append(f'\\citeauthor{{{key[sid]}}}~\\cite{{{key[sid]}}} & '+' & '.join(cells)+f' & {fmt(nota[sid])} & {esc(peso[sid])}\\\\')
L+=['\\bottomrule','\\end{tabular}']
open(f'{out}/qa.tex','w').write('\n'.join(L))
# números para o texto
ev=wb['Evidencia_RQ4']
nums={}
for r in ev.iter_rows(values_only=True):
    if r[0] is not None and r[1] is not None: nums[str(r[0])]=r[1]
print({k:v for k,v in nums.items() if k not in('Categoria',)})
qm=[qa.cell(r,11).value for r in range(2,12)]
import statistics
print('QA media',statistics.mean(qm),'mediana',statistics.median(qm))
