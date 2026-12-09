# Gera Extracao_QA_RSL_LCNC.xlsx (pré-preenchido por IA; conferência humana pendente)
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

F=lambda **k: Font(name='Arial', size=10, **k)
HDR=PatternFill('solid', fgColor='1F3864'); HF=Font(name='Arial', size=10, bold=True, color='FFFFFF')
INP=Font(name='Arial', size=10, color='0000FF')       # entradas (dados extraídos)
thin=Side(style='thin', color='BFBFBF'); BR=Border(left=thin,right=thin,top=thin,bottom=thin)
WR=Alignment(wrap_text=True, vertical='top')

wb=openpyxl.Workbook()

# ---------------------------------------------------------------- dados
studies=[
 # id, ref curta, ano, veículo, doi, tipo, nível, plataforma, perfil, citizen, IA, origem
 ('IEEE-013','Kothapalli e Vuppu',2026,'SoutheastCon 2026','10.1109/SOUTHEASTCON63549.2026.11476427','Experimento',3,'Oracle APEX 24.1 + Select AI','Desenvolvedores profissionais e analistas de negócio sem SQL','Parcial','Sim','Busca A'),
 ('IEEE-031','Wepper e Schlackl',2025,'IEEE Software','10.1109/MS.2025.3640399','Estudo de caso',3,'LCDP não nomeada (banco alemão, FINBANK)','Citizen developers','Sim','Não','Busca A'),
 ('IEEE-040','Horsky e Saghiri',2026,'ACDSA 2026','10.1109/ACDSA67686.2026.11467789','Estudo de caso',3,'n8n (Zapier e Make.com em comparação qualitativa)','Administradores de sistemas e equipes mistas','Não','Não','Busca A'),
 ('IEEE-090','Piridi, Koduri e Asundi',2025,'ASIANCON 2025','10.1109/ASIANCON66527.2025.11281047','Outro (revisão narrativa sem método)',4,'Microsoft Power Platform','Citizen developers','Sim','Sim','Busca A'),
 ('IEEE-109','Khalfaoui, Khalfaoui e Azmani',2025,'IEEE Access','10.1109/ACCESS.2025.3589285','Proposta com avaliação',3,'FSMicroGenerator (MEAN, microsserviços)','Desenvolvedores profissionais juniores','Não','Não','Busca A'),
 ('IEEE-178','Käss, Strahringer e Westner',2023,'IEEE Access','10.1109/ACCESS.2023.3258539','Survey (entrevistas e Delphi)',4,'LCDPs em geral (Microsoft citada)','Profissionais e citizen developers','Parcial','Não','Busca A'),
 ('IEEE-183','Cui et al.',2023,'ICNC-FSKD 2023','10.1109/ICNC-FSKD59587.2023.10280886','Proposta com avaliação',3,'Plataforma low-code da State Grid','Pessoal de negócio de empresa elétrica','Não','Não','Busca A'),
 ('IEEE-186','Ihirwe et al.',2022,'QRS 2022','10.1109/QRS57517.2022.00065','Análise de aplicações e plataformas',3,'11 plataformas MDE e 6 LCDPs para IoT','Engenheiros de IoT','Não','Não','Busca A'),
 ('IEEE-194','Huang et al.',2022,'ICKECS 2022','10.1109/ICKECS56523.2022.10059731','Proposta com avaliação',3,'Sistema de dessensibilização low-code (Guangxi Power Grid)','Gerentes e funcionários de empresa elétrica','Não','Não','Busca A'),
 ('SB1-002','Lourenço, Gasiba e Pinto-Albuquerque',2023,'CYBER 2023 (IARIA)','','Análise de aplicações e plataformas',3,'21 LCDPs (Mendix, OutSystems, Salesforce, Appian etc.)','Desenvolvedor típico de LCDP, descrito como inexperiente','Parcial','Não','Snowballing'),
]
ids=[s[0] for s in studies]; N=len(ids)

qa={ # Q1..Q7 ; 'NA' quando não se aplica
 'IEEE-013':[1,.5,.5,1,.5,1,1],'IEEE-031':[.5,1,.5,.5,.5,0,.5],'IEEE-040':[1,.5,.5,.5,.5,.5,'NA'],
 'IEEE-090':[1,.5,0,0,.5,0,0],'IEEE-109':[1,.5,1,.5,.5,1,1],'IEEE-178':[1,1,1,1,1,1,'NA'],
 'IEEE-183':[.5,.5,0,0,.5,0,.5],'IEEE-186':[1,1,1,1,1,1,.5],'IEEE-194':[1,.5,.5,.5,.5,0,.5],
 'SB1-002':[.5,.5,.5,1,1,1,'NA']}
qa_note={
 'IEEE-013':'Objetivos claros; contexto e método parciais (organização genérica, base React assimétrica); testes adversariais com taxas de contorno. Estatísticas muito fortes (d = 8,2; 37x) com n = 12 pedem conferência.',
 'IEEE-031':'Método descrito de forma resumida (artigo de revista profissional); riscos vêm da literatura, não de medições; sem seção de ameaças à validade; eficácia medida por adoção, não por segurança.',
 'IEEE-040':'SWOT ancorado em dois casos; métricas de desempenho citadas sem números; o texto traz instrução residual de template ("Authors are encouraged to adjust the reported values"); QA7 não se aplica.',
 'IEEE-090':'Sem seção de método. "+20 estudos de caso", "entrevistas empíricas" e percentuais aparecem sem fonte, amostra ou método. CI4 duvidoso; levar à sessão de consenso.',
 'IEEE-109':'Método e ameaças bem descritos, código público; equipes assimétricas e normalização por escopo; segurança medida só por cobertura de requisitos não funcionais, sem teste de vulnerabilidades.',
 'IEEE-178':'Entrevistas e Delphi com 17 especialistas, três rodadas, Kendall\'s W, ameaças à validade; segurança é um entre 31 fatores. QA7 não se aplica.',
 'IEEE-183':'Quatro páginas; ganhos percentuais sem conjuntos de dados, baselines ou repetições; riscos afirmados sem evidência; sem limitações.',
 'IEEE-186':'Método e dados descritos, limitações declaradas; modelo validado só pelos autores em 17 plataformas.',
 'IEEE-194':'Sistema e teste de tempo descritos de forma resumida; riscos citados da literatura; sem limitações.',
 'SB1-002':'Sem questões formais; busca no CVE Details sem total de CVEs nem janela; seis entrevistas; limitações declaradas; mitigações não avaliadas (QA7 não se aplica).'}

# ---- matrizes (código: M medido/observado no estudo; P percepção de especialistas; A afirmado/citado sem dados próprios)
risks=[('R1','Controle de acesso e autenticação','CWE-284, CWE-287','A01, A07'),
 ('R2','Injeção, XSS, CSRF e validação de entrada','CWE-20, 79, 89, 352','A03'),
 ('R3','Criptografia e proteção de dados','CWE-311, CWE-327','A02'),
 ('R4','Exposição e vazamento de dados','CWE-200','A01, A02'),
 ('R5','Configuração insegura e permissões excessivas','CWE-16, CWE-732','A05'),
 ('R6','Integrações e componentes de terceiros','CWE-1104, CWE-937','A06, A08'),
 ('R7','Lógica de negócio e falhas de projeto','CWE-840','A04'),
 ('R8','Disponibilidade e escalabilidade','CWE-400','—'),
 ('R9','Conformidade, governança e shadow IT','sem CWE (organizacional)','—'),
 ('R10','Riscos específicos de IA','sem CWE','OWASP LLM Top 10 (LLM01)')]
risk_m={
 'IEEE-013':{'R1':'M','R2':'M','R4':'M','R10':'M'},
 'IEEE-031':{'R4':'A','R8':'A','R9':'M'},
 'IEEE-040':{'R5':'A','R6':'A','R8':'A','R9':'A'},
 'IEEE-090':{'R1':'A','R4':'A','R5':'A','R6':'A','R9':'A','R10':'A'},
 'IEEE-109':{'R2':'A','R4':'A','R9':'A','R10':'A'},
 'IEEE-178':{'R9':'P'},
 'IEEE-183':{'R3':'A','R4':'A'},
 'IEEE-186':{'R1':'M','R3':'M'},
 'IEEE-194':{'R3':'A','R4':'A'},
 'SB1-002':{'R1':'M','R2':'M','R4':'M','R5':'A','R6':'M','R7':'M'}}
risk_note={
 'IEEE-013':'Contornos do RLS: 6 de 140 prompts adversariais (SQLi via linguagem natural 3/50; escalada de privilégio 1/20; exposição de dado sensível 2/40; exfiltração 0/30). Alucinação NL2SQL 4,2%.',
 'IEEE-031':'Riscos de shadow IT, vazamento e escalabilidade vêm da literatura; o caso mostra falhas de processo (um projeto falhou por análise insuficiente) e preocupação de segurança após o deploy self-service (2024).',
 'IEEE-040':'Ameaças do SWOT: credenciais mal configuradas ampliam o raio de explosão, lacunas de auditoria, falha do orquestrador único, mudanças sem revisão, residência de dados em SaaS.',
 'IEEE-090':'Conectores mal configurados, políticas DLP desiguais, acesso não autorizado em integrações (SAP, Salesforce), dívida técnica sem dono, viés e opacidade de IA; sem método descrito.',
 'IEEE-109':'Riscos citados como motivação (shadow IT, segurança do código gerado por IA); as ameaças (injeção, XSS, CSRF) aparecem como o que a ferramenta trata, sem teste de vulnerabilidades.',
 'IEEE-178':'"Medo de riscos de segurança, conformidade e privacidade" e "falta de governança" ficaram na metade superior do ranking de inibidores em todas as rodadas.',
 'IEEE-183':'Riscos de segurança de dados e vazamento de privacidade em computação colaborativa afirmados sem evidência.',
 'IEEE-186':'Segurança é a característica menos atendida: suporte médio de 5,5% nas plataformas MDE e 36,7% nas LCDPs (confidencialidade, integridade, não repúdio, responsabilização).',
 'IEEE-194':'Vazamento de dados sensíveis em bancos relacionais e reversibilidade da dessensibilização, por citação.',
 'SB1-002':'Top 3 por perspectiva: plataforma (XSS, SQLi, CSRF), desenvolvedor (controle de acesso e funções administrativas, lógica de negócio, injeções), plugins (plugins customizados, vazamento de dados, acesso não autorizado).'}

factors=[('F1','Plataforma: controles de segurança limitados ou fracos por padrão','Plataforma'),
 ('F2','Plataforma: plugins, conectores e componentes de terceiros','Plataforma'),
 ('F3','Desenvolvedor: falta de conhecimento ou experiência em segurança','Perfil do desenvolvedor'),
 ('F4','Organização: shadow IT e falta de supervisão','Organizacional'),
 ('F5','Organização: falta de governança, políticas e treinamento','Organizacional'),
 ('F6','Organização: ciclo de vida e propriedade dos aplicativos sem gestão','Organizacional')]
fact_m={
 'IEEE-013':{'F3':'A'},
 'IEEE-031':{'F1':'A','F3':'A','F4':'M','F5':'M'},
 'IEEE-040':{'F2':'A','F5':'A'},
 'IEEE-090':{'F2':'A','F3':'A','F4':'A','F5':'A','F6':'A'},
 'IEEE-109':{'F3':'A','F4':'A'},
 'IEEE-178':{'F3':'P','F4':'P','F5':'P'},
 'IEEE-183':{},
 'IEEE-186':{'F1':'M'},
 'IEEE-194':{},
 'SB1-002':{'F1':'M','F2':'M','F3':'A'}}

mits=[('M1','Governança, papéis e processo DevSecOps'),
 ('M2','Centro de Excelência, treinamento e capacitação'),
 ('M3','Controles nativos de acesso e dados (RLS, RBAC, mascaramento, DLP, cofre de credenciais)'),
 ('M4','Criptografia, privacidade e dessensibilização'),
 ('M5','Varredura e testes de segurança automatizados no pipeline'),
 ('M6','Auditoria, observabilidade e rastreabilidade'),
 ('M7','Avaliação de qualidade e segurança de plataformas e plugins'),
 ('M8','Diretrizes de IA responsável, XAI e humano no laço')]
# E avaliada empiricamente no estudo; P proposta sem avaliação; C recomendada com base em literatura ou opinião
mit_m={
 'IEEE-013':{'M3':'E','M6':'E','M8':'P'},
 'IEEE-031':{'M1':'E','M2':'E','M5':'P'},
 'IEEE-040':{'M1':'P','M2':'P','M3':'P','M6':'P'},
 'IEEE-090':{'M1':'C','M2':'C','M3':'C','M6':'C','M8':'C'},
 'IEEE-109':{'M3':'P','M4':'P','M5':'P','M6':'P'},
 'IEEE-178':{},
 'IEEE-183':{'M4':'E'},
 'IEEE-186':{'M7':'E'},
 'IEEE-194':{'M4':'E'},
 'SB1-002':{'M7':'C','M3':'C'}}
mit_note={
 'IEEE-013':'RLS, VPD e mascaramento bloquearam 95,7% dos 140 prompts adversariais; recusa dos LLMs >98% em prompts óbvios; contornos mais frequentes com prompts ofuscados.',
 'IEEE-031':'Processo de 4 fases e 10 passos, time DevSecOps de 3 pessoas; avaliado por adoção (5 projetos em 2022, 12 em 2023, 25 em 2024 e mais de 50 previstos em 2025, com o mesmo time de 3 pessoas), não por vulnerabilidades evitadas.',
 'IEEE-040':'Arquitetura híbrida (LCNC orquestra, ferramentas nativas executam), credenciais com menor privilégio, templates com guardrails; sem medição.',
 'IEEE-090':'DLP, controle de acesso, auditoria automatizada, CoE e padrões de IA responsável; os "testes" citados não têm método.',
 'IEEE-109':'JWT, RBAC, criptografia, rate limiting, SAST, varredura de dependências, detecção de segredos, varredura de imagem e Checkov; eficácia contra vulnerabilidades não medida.',
 'IEEE-178':'Não propõe mitigação; fornece o ranking de inibidores.',
 'IEEE-183':'Busca criptográfica verificável, agregação robusta em TEE, interseção privada de conjuntos; ganhos percentuais sem método.',
 'IEEE-186':'Modelo de qualidade (ISO/IEC 25010) aplicado a 17 plataformas para apoiar a escolha.',
 'IEEE-194':'Dessensibilização dinâmica por reescrita de SQL e processamento do result set, esquema KAD3 (k-anonimato); teste de tempo de resposta.',
 'SB1-002':'Diretrizes gerais (avaliar plugins, cuidar com produtos descontinuados, verificar malware); validadas por especialistas, sem teste.'}

ia=[ # estudo, modalidade, risco, mitigação, evidência
 ('IEEE-013','Assistida (Select AI converte linguagem natural em SQL)','Alucinação de esquema e tabela (4,2%), injeção de prompt semântica, contorno por prompts ofuscados','RLS/VPD/mascaramento sobre o SQL gerado, contexto de esquema, auditoria','Medida (140 prompts, 1.250 consultas)'),
 ('IEEE-090','Orientada (IA embutida em fluxos do Power Automate)','Viés, opacidade das decisões, privacidade, falta de responsabilização','Padrões de IA responsável, XAI, humano no laço, CoE','Afirmada, sem método'),
 ('IEEE-109','Contraste (GenAI como alternativa a gerar código)','Código gerado por IA com falhas de segurança e dependência da qualidade dos dados de treino','Geração determinística por templates','Citada da literatura'),
 ('IEEE-031','Menção','Agentes de IA criados por unidades de negócio, sem profissionais','Processo DevSecOps análogo','Sem evidência'),
 ('IEEE-040','Menção','Orquestração de modelos de ML como oportunidade; risco não avaliado','—','Sem evidência')]

# ---------------------------------------------------------------- planilhas
def style_header(ws,row,ncol):
    for c in range(1,ncol+1):
        x=ws.cell(row,c); x.fill=HDR; x.font=HF; x.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center'); x.border=BR

# Leia-me
ws=wb.active; ws.title='Leia-me'
lines=[('Formulário de extração e avaliação de qualidade (QA)',True),
 ('RSL sobre riscos de segurança em Low-Code/No-Code por citizen developers, 2022–2026. Estudos: os 9 incluídos na triagem 2 da busca A (IEEE Xplore) e 1 incluído no snowballing (iteração 1, backward).',False),
 ('Estado: PRÉ-PREENCHIDO COM APOIO DE IA (seção 11.1 do protocolo). A conferência de cada linha por um segundo revisor humano é etapa futura, como o Kappa da triagem 1. As notas de QA e o nível de evidência são propostas, não decisões finais.',False),
 ('Convenções: células azuis são dados extraídos (entrada); células pretas são fórmulas. Nada nas abas de contagem é digitado.',False),
 ('Códigos das matrizes de risco e de fatores: M = medido ou observado nos dados do próprio estudo; P = percepção de especialistas coletada pelo estudo; A = afirmado ou citado, sem dados próprios.',False),
 ('Códigos da matriz de mitigação: E = avaliada empiricamente no estudo (a avaliação pode medir adoção ou desempenho, não necessariamente a eficácia contra vulnerabilidades); P = proposta sem avaliação; C = recomendada com base em literatura ou opinião.',False),
 ('QA: Sim = 1, Parcial = 0,5, Não = 0, NA = não se aplica. Nota = soma / questões aplicáveis. Peso: Alto ≥ 0,75; Médio de 0,50 a 0,74; Baixo < 0,50. A nota pesa na síntese e na análise de sensibilidade; nenhum estudo é excluído por nota (protocolo, seção 8).',False),
 ('Nível de evidência: 1 a 4, conforme a seção 8 do protocolo. A hierarquia não prevê estudo de caso sem grupo de comparação nem análise observacional de CVEs; esses casos foram colocados no nível 3 e a lacuna está registrada para revisão do protocolo.',False),
 ('Abas: Estudos, QA, Riscos_RQ1, Fatores_RQ2, Mitigacoes_RQ3, Evidencia_RQ4, IA_RQ5.',False)]
for i,(t,b) in enumerate(lines,1):
    c=ws.cell(i,1,t); c.font=Font(name='Arial',size=12 if b else 10,bold=b); c.alignment=WR
ws.column_dimensions['A'].width=130
for i in range(2,len(lines)+1): ws.row_dimensions[i].height=45

# Estudos
ws=wb.create_sheet('Estudos')
h=['ID','Autores (curto)','Ano','Veículo','DOI','Tipo de estudo','Nível de evidência','Plataforma LCNC','Perfil do desenvolvedor','Citizen developer central?','IA no estudo?','Origem']
for j,x in enumerate(h,1): ws.cell(1,j,x)
style_header(ws,1,len(h))
for i,s in enumerate(studies,2):
    for j,v in enumerate(s,1):
        c=ws.cell(i,j,v); c.font=INP; c.alignment=WR; c.border=BR
for col,w in zip('ABCDEFGHIJKL',[10,24,7,20,36,28,10,34,34,12,10,12]): ws.column_dimensions[col].width=w
ws.freeze_panes='B2'
r=N+3
ws.cell(r,1,'Nota: SB1-002 (Lourenço et al.) não tem DOI; consta em CYBER 2023, IARIA, pp. 12–18, repositório ISCTE-IUL (hdl.handle.net/10071/29454).').font=F(italic=True)

# QA
ws=wb.create_sheet('QA')
h=['ID','QA1 objetivos','QA2 contexto','QA3 método','QA4 evidência dos riscos','QA5 resultados sustentados','QA6 limitações','QA7 solução avaliada','Soma','Aplicáveis','Nota normalizada','Peso na síntese','Justificativa do revisor (pré-preenchida)']
for j,x in enumerate(h,1): ws.cell(1,j,x)
style_header(ws,1,len(h))
for i,sid in enumerate(ids,2):
    ws.cell(i,1,sid).font=INP
    for q,v in enumerate(qa[sid]):
        c=ws.cell(i,2+q,v); c.font=INP; c.alignment=Alignment(horizontal='center')
    ws.cell(i,9,f'=SUM(B{i}:H{i})')
    ws.cell(i,10,f'=COUNT(B{i}:H{i})')
    ws.cell(i,11,f'=I{i}/J{i}'); ws.cell(i,11).number_format='0.00'
    ws.cell(i,12,f'=IF(K{i}>=0.75,"Alto",IF(K{i}>=0.5,"Médio","Baixo"))')
    c=ws.cell(i,13,qa_note[sid]); c.font=INP; c.alignment=WR
    for j in range(1,14): ws.cell(i,j).border=BR
    for j in (9,10,11,12): ws.cell(i,j).alignment=Alignment(horizontal='center'); ws.cell(i,j).font=F()
e=N+1
ws.cell(e+2,1,'Média').font=F(bold=True); ws.cell(e+2,11,f'=AVERAGE(K2:K{e})'); ws.cell(e+2,11).number_format='0.00'
ws.cell(e+3,1,'Mediana').font=F(bold=True); ws.cell(e+3,11,f'=MEDIAN(K2:K{e})'); ws.cell(e+3,11).number_format='0.00'
for lab,rr in (('Peso Alto',e+4),('Peso Médio',e+5),('Peso Baixo',e+6)):
    ws.cell(rr,1,lab).font=F(bold=True); ws.cell(rr,11,f'=COUNTIF(L2:L{e},"{lab.split()[1]}")')
dv=DataValidation(type='list',formula1='"1,0.5,0,NA"',allow_blank=False); ws.add_data_validation(dv); dv.add(f'B2:H{e}')
ws.column_dimensions['A'].width=10
for col in 'BCDEFGH': ws.column_dimensions[col].width=13
for col,w in zip('IJKL',[8,10,12,12]): ws.column_dimensions[col].width=w
ws.column_dimensions['M'].width=90
ws.freeze_panes='B2'; ws.row_dimensions[1].height=42

def matrix(name, cats, data, notes, extra_head, codes_label, count_codes):
    ws=wb.create_sheet(name)
    h=['ID','Nota QA']+[f'{c[0]} {c[1]}' for c in cats]+['Dados do autor (separados da inferência do revisor)']
    for j,x in enumerate(h,1): ws.cell(1,j,x)
    style_header(ws,1,len(h)); ws.row_dimensions[1].height=75
    k=len(cats)
    for i,sid in enumerate(ids,2):
        ws.cell(i,1,sid).font=INP
        ws.cell(i,2,f'=INDEX(QA!$K$2:$K${N+1},MATCH(A{i},QA!$A$2:$A${N+1},0))'); ws.cell(i,2).number_format='0.00'
        for j,c in enumerate(cats):
            v=data[sid].get(c[0],'')
            x=ws.cell(i,3+j,v if v else None); x.font=INP; x.alignment=Alignment(horizontal='center')
        n=ws.cell(i,3+k,notes[sid]); n.font=INP; n.alignment=WR
        for j in range(1,4+k): ws.cell(i,j).border=BR
        ws.row_dimensions[i].height=60
    base=N+3
    labels=[('Estudos que reportam (todos)',lambda col: f'=COUNTIF({col}2:{col}{N+1},"?*")'),
            ('  com código '+count_codes[0][0]+' ('+count_codes[0][1]+')',lambda col: f'=COUNTIF({col}2:{col}{N+1},"{count_codes[0][0]}")'),
            ('Sensibilidade: só estudos com nota QA ≥ 0,50',lambda col: f'=COUNTIFS({col}2:{col}{N+1},"?*",$B$2:$B${N+1},">=0.5")'),
            ('Sensibilidade: só estudos com nota QA ≥ 0,75',lambda col: f'=COUNTIFS({col}2:{col}{N+1},"?*",$B$2:$B${N+1},">=0.75")')]
    for q,(lab,fn) in enumerate(labels):
        ws.cell(base+q,1,lab).font=F(bold=True)
        for j in range(k): ws.cell(base+q,3+j,fn(L(3+j))).alignment=Alignment(horizontal='center')
    ws.cell(base+len(labels)+1,1,codes_label).font=F(italic=True)
    ws.column_dimensions['A'].width=34; ws.column_dimensions['B'].width=8
    for j in range(k): ws.column_dimensions[L(3+j)].width=15
    ws.column_dimensions[L(3+k)].width=90
    ws.freeze_panes='C2'
    return ws

ws=matrix('Riscos_RQ1',risks,risk_m,risk_note,None,'M = medido ou observado no estudo; P = percepção de especialistas; A = afirmado ou citado, sem dados próprios.',[('M','medido')])
# coluna auxiliar: estudo tem algum dado medido?
ws.cell(1,14,'Tem dado medido (M)?'); style_header(ws,1,14)
ws.cell(1,14).fill=HDR; ws.cell(1,14).font=HF; ws.cell(1,14).alignment=Alignment(wrap_text=True,vertical='center',horizontal='center')
for i in range(2,N+2):
    ws.cell(i,14,f'=IF(COUNTIF(C{i}:L{i},"M")>0,"Sim","Não")').alignment=Alignment(horizontal='center')
ws.column_dimensions['N'].width=14
# mapeamento CWE/OWASP
base=N+9
ws.cell(base,1,'Enquadramento dos tipos de risco').font=F(bold=True)
for j,x in enumerate(['Código','Tipo de risco','CWE','OWASP Top 10 (2021)'],1):
    ws.cell(base+1,j,x)
style_header(ws,base+1,4)
for i,rk in enumerate(risks):
    for j,v in enumerate(rk,1):
        c=ws.cell(base+2+i,j,v); c.font=INP; c.border=BR; c.alignment=WR

matrix('Fatores_RQ2',factors,fact_m,{s:risk_note[s] if False else '' for s in ids},None,'M = medido ou observado no estudo; P = percepção de especialistas; A = afirmado ou citado, sem dados próprios.',[('M','medido')])
# preenche notas de fatores
wsF=wb['Fatores_RQ2']
fnotes={
 'IEEE-013':'Analistas de negócio sem SQL usam linguagem natural; 78% das tarefas concluídas contra 52% com SQL (ganho de acesso, sem medir vulnerabilidades).',
 'IEEE-031':'Citizen developers sem conhecimento de segurança; shadow IT contorna guardrails de TI; deploy self-service criou preocupação nova em 2024.',
 'IEEE-040':'Credenciais e permissões amplas; riscos de SaaS e de mudanças sem revisão; políticas e guardrails como oportunidade.',
 'IEEE-090':'Usuários não técnicos usam IA sem entender limites; DLP e políticas aplicadas de forma desigual; apps sem dono viram dívida técnica.',
 'IEEE-109':'Shadow IT cresce quando não há governança; uso excessivo de IA enfraquece habilidades de resolução de problemas.',
 'IEEE-178':'Inibidores no topo do ranking: cultura e resistência à mudança, medo de riscos de segurança, falta de governança, falta de desenvolvedores LCDP e desenvolvimento complexo demais para citizen developers.',
 'IEEE-183':'Sem fatores causais discutidos.','IEEE-194':'Sem fatores causais discutidos.',
 'IEEE-186':'Plataformas MDE implantadas offline dão pouca atenção à segurança; LCDPs em nuvem são mais expostas, mas também cobrem pouco.',
 'SB1-002':'Plataforma exige monitoramento, hardening e patching; plugins customizados com poucos recursos de segurança; desenvolvedor típico é inexperiente.'}
for i,sid in enumerate(ids,2):
    wsF.cell(i,3+len(factors),fnotes[sid]).font=INP; wsF.cell(i,3+len(factors)).alignment=WR

wsM=matrix('Mitigacoes_RQ3',mits,mit_m,mit_note,None,'E = avaliada empiricamente (adoção ou desempenho, não necessariamente eficácia contra vulnerabilidades); P = proposta sem avaliação; C = recomendada com base em literatura ou opinião.',[('E','avaliada')])

# Evidência RQ4
ws=wb.create_sheet('Evidencia_RQ4')
ws.cell(1,1,'RQ4: métodos, níveis de evidência e lacunas').font=Font(name='Arial',size=12,bold=True)
r=3
def block(title,labels,col,r):
    ws.cell(r,1,title).font=F(bold=True); r+=1
    ws.cell(r,1,'Categoria'); ws.cell(r,2,'Estudos'); ws.cell(r,3,'% do total'); style_header(ws,r,3); r+=1
    first=r
    for lab in labels:
        ws.cell(r,1,lab)
        crit = lab if isinstance(lab,(int,float)) else f'"{lab}"'
        ws.cell(r,2,f'=COUNTIF(Estudos!${col}$2:${col}${N+1},{crit if isinstance(lab,(int,float)) else chr(34)+lab+chr(34)})')
        ws.cell(r,3,f'=B{r}/COUNTA(Estudos!$A$2:$A${N+1})'); ws.cell(r,3).number_format='0%'
        for j in (1,2,3): ws.cell(r,j).border=BR
        r+=1
    ws.cell(r,1,'Total').font=F(bold=True); ws.cell(r,2,f'=SUM(B{first}:B{r-1})'); ws.cell(r,2).font=F(bold=True)
    return r+2
r=block('Por tipo de estudo',['Experimento','Estudo de caso','Survey (entrevistas e Delphi)','Análise de aplicações e plataformas','Proposta com avaliação','Outro (revisão narrativa sem método)'],'F',r)
r=block('Por nível de evidência',[1,2,3,4],'G',r)
r=block('Por ano',[2022,2023,2024,2025,2026],'C',r)
r=block('Citizen developer central?',['Sim','Parcial','Não'],'J',r)
r=block('IA no estudo?',['Sim','Não'],'K',r)
r=block('Origem',['Busca A','Snowballing'],'L',r)
ws.cell(r,1,'Estudos que medem segurança com dados próprios (código M em alguma categoria de risco)').font=F(bold=True)
ws.cell(r,2,f'=COUNTIF(Riscos_RQ1!$N$2:$N${N+1},"Sim")')
ws.column_dimensions['A'].width=70; ws.column_dimensions['B'].width=12; ws.column_dimensions['C'].width=12

# IA RQ5
ws=wb.create_sheet('IA_RQ5')
h=['ID','Modalidade de IA','Risco reportado','Mitigação','Evidência']
for j,x in enumerate(h,1): ws.cell(1,j,x)
style_header(ws,1,5)
for i,row in enumerate(ia,2):
    for j,v in enumerate(row,1):
        c=ws.cell(i,j,v); c.font=INP; c.alignment=WR; c.border=BR
    ws.row_dimensions[i].height=60
for col,w in zip('ABCDE',[10,34,50,44,28]): ws.column_dimensions[col].width=w
ws.cell(len(ia)+3,1,'Estudos com IA como risco analisado (modalidade Assistida ou Orientada)').font=F(bold=True)
ws.cell(len(ia)+3,5,f'=COUNTIF(B2:B{len(ia)+1},"Assistida*")+COUNTIF(B2:B{len(ia)+1},"Orientada*")')

for w in wb.worksheets:
    for row in w.iter_rows():
        for c in row:
            if c.font is None or c.font.name!='Arial':
                c.font=Font(name='Arial',size=10,bold=c.font.bold if c.font else False,color=c.font.color if c.font else None)
wb.save('../extraction/Extracao_QA_RSL_LCNC.xlsx')
print('ok')
