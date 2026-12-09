import re, random
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

SRC = "../search/ieee_export_2026-11-05_204_registros.csv"
OUT = "Triagem_RSL_LCNC_regerada.xlsx"

df = pd.read_csv(SRC)
ILLEGAL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
def clean(v):
    if pd.isna(v):
        return ""
    return ILLEGAL.sub("", str(v)).strip()

for c in ["Document Title", "Authors", "Publication Title", "Abstract", "Author Keywords", "DOI",
          "Document Identifier", "PDF Link", "IEEE Terms"]:
    df[c] = df[c].map(clean)

# ---- facetas / alertas (derivados do texto; documentados na aba Leia-me) ----
TAK = (df["Document Title"] + " | " + df["Abstract"] + " | " + df["Author Keywords"] + " | " + df["IEEE Terms"]).str.lower()
F1 = re.compile(r"low[- ]code|no[- ]code|\blcnc\b|\blcdp\b")
F3 = re.compile(r"secur|vulnerab|threat|risk|privacy|data leak|data breach|access control|compliance|governance|audit")
F2 = re.compile(r"citizen develop|citizen development|end-user develop|business user|non-professional developer|shadow it")
F4 = re.compile(r"ai-assisted development|ai-driven development|ai pair programming|ai code generation|generative ai|large language model|\bllm|copilot")
SEC = re.compile(r"systematic (literature )?review|mapping study|systematic mapping|literature review|tertiary study")
df["f1f3"] = TAK.str.contains(F1) & TAK.str.contains(F3)
df["f2"] = TAK.str.contains(F2)
df["f4"] = TAK.str.contains(F4)
df["sec"] = (df["Document Title"] + " | " + df["Abstract"]).str.lower().str.contains(SEC)

BOOK = {"Packt Publishing eBooks", "River eBook Chapters", "Wiley AI eBook Chapters"}
def alertas(r):
    a = []
    if r["Document Identifier"] in BOOK:
        a.append("Livro ou capítulo de editora: se for guia de ferramenta, verificar CE3")
    if r["Document Identifier"] == "IEEE Standards":
        a.append("Norma IEEE: verificar CI4 e CE3")
    if r["sec"]:
        a.append("Possível estudo secundário: verificar CE2")
    if not r["f1f3"]:
        a.append("Termos fora de título, resumo e palavras-chave: verificar CI1 e CI2")
    return "; ".join(a)
df["Alerta"] = df.apply(alertas, axis=1)

df = df.sort_values(["Publication Year", "Document Title"], ascending=[False, True]).reset_index(drop=True)
df["ID"] = [f"IEEE-{i+1:03d}" for i in range(len(df))]

rng = random.Random(20261106)
pilot_idx = set(rng.sample(range(len(df)), 20))
df["Piloto"] = ["Sim" if i in pilot_idx else "Não" for i in range(len(df))]

N = len(df)
LAST = N + 1  # ultima linha de dados (cabecalho na linha 1)

# ---- estilos ----
FONT = "Arial"
f_norm = Font(name=FONT, size=10)
f_bold = Font(name=FONT, size=10, bold=True)
f_head = Font(name=FONT, size=10, bold=True, color="FFFFFF")
f_title = Font(name=FONT, size=14, bold=True)
fill_head = PatternFill("solid", fgColor="1F3864")
fill_input = PatternFill("solid", fgColor="FFF2CC")
fill_auto = PatternFill("solid", fgColor="E7E6E6")
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap_top = Alignment(wrap_text=True, vertical="top")
center_top = Alignment(horizontal="center", vertical="top", wrap_text=True)

wb = Workbook()

def style_header(ws, row, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = f_head
        cell.fill = fill_head
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cell.border = border

# =====================================================================
# 1. Leia-me
# =====================================================================
ws = wb.active
ws.title = "Leia-me"
ws.sheet_view.showGridLines = False
ws["A1"] = "Triagem 1 (título e resumo): RSL sobre segurança em Low-Code/No-Code"
ws["A1"].font = f_title
lines = [
    ("Origem dos dados", f"Exportação CSV da IEEE Xplore (busca A, 2022 a 2026): {N} registros. A página de resultados mostrou 217 na busca do piloto, então há 13 registros a investigar (ver aba Registro de busca)."),
    ("Regra de decisão", "Cada revisor marca Incluir, Talvez ou Excluir. Pelo protocolo, o estudo só sai se os DOIS marcarem Excluir. Qualquer outra combinação avança para a leitura do texto completo."),
    ("Quem preenche o quê", "Revisor 1 preenche só a aba Triagem R1. Revisor 2 preenche só a aba Triagem R2. As colunas amarelas são as únicas para preencher. As demais são informativas ou calculadas."),
    ("Triagem cega", "A planilha única não impede um revisor de abrir a aba do outro. Para a triagem ser de fato independente, cada revisor trabalha numa cópia do arquivo e depois cola a sua coluna de decisão na planilha principal."),
    ("Piloto", "A coluna Piloto marca 20 registros sorteados (semente 20261106) para a calibração. Ambos os revisores avaliam essa amostra primeiro, e o Kappa do piloto aparece na aba Kappa. Se ficar abaixo de 0,61, o grupo reúne-se para esclarecer os critérios antes de seguir."),
    ("Colunas de alerta", "Calculadas automaticamente a partir do texto e servem só de lembrete. Não excluem nada. Citizen developer e IA marcam registros com termos da faceta F2 ou F4 em título, resumo ou palavras-chave. A faixa de alerta pode errar, então a decisão é sempre do revisor."),
    ("Critério ao excluir", "Ao marcar Excluir, informe o critério na coluna ao lado (CE1 a CE7, ou CI1 a CI5 quando o estudo não atende ao critério de inclusão). Os critérios completos estão na aba Critérios."),
    ("Se a contagem mudar", "A aba Consolidado e a aba Kappa usam as linhas 2 a " + str(LAST) + ". Se acrescentarem registros, copiem as fórmulas para baixo e estendam os intervalos das fórmulas da aba Kappa."),
]
r = 3
for k, v in lines:
    ws.cell(row=r, column=1, value=k).font = f_bold
    c = ws.cell(row=r, column=2, value=v)
    c.font = f_norm
    c.alignment = wrap_top
    ws.cell(row=r, column=1).alignment = wrap_top
    r += 1
r += 1
ws.cell(row=r, column=1, value="Exemplo de preenchimento (linha fictícia, não está nas abas de triagem)").font = f_bold
r += 1
ex_head = ["ID", "Decisão", "Critério", "Observações"]
for i, h in enumerate(ex_head, start=1):
    ws.cell(row=r, column=i, value=h)
style_header(ws, r, 4)
r += 1
ex = ["IEEE-000", "Talvez", "", "O resumo não deixa claro se há análise de segurança. Ler o texto completo."]
for i, v in enumerate(ex, start=1):
    c = ws.cell(row=r, column=i, value=v)
    c.font = f_norm
    c.fill = fill_input if i >= 2 else fill_auto
    c.border = border
    c.alignment = wrap_top
r += 1
ex2 = ["IEEE-001", "Excluir", "CE4", "Cita low-code apenas como exemplo de contexto, sem análise."]
for i, v in enumerate(ex2, start=1):
    c = ws.cell(row=r, column=i, value=v)
    c.font = f_norm
    c.fill = fill_input if i >= 2 else fill_auto
    c.border = border
    c.alignment = wrap_top
ws.column_dimensions["A"].width = 26
ws.column_dimensions["B"].width = 14
ws.column_dimensions["C"].width = 14
ws.column_dimensions["D"].width = 90
# a coluna B das linhas de texto precisa ser larga: mesclar B:D
for rr in range(3, 3 + len(lines)):
    ws.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=4)
    ws.row_dimensions[rr].height = 44

# =====================================================================
# 2. Critérios
# =====================================================================
wc = wb.create_sheet("Critérios")
wc["A1"] = "Critérios de inclusão e exclusão (seção 6 do protocolo)"
wc["A1"].font = f_title
crit = [
    ("CI1", "Inclusão", "Aborda segurança (vulnerabilidades, riscos, ameaças, privacidade, conformidade ou governança de segurança) em aplicações ou plataformas LCNC."),
    ("CI2", "Inclusão", "Trata de desenvolvimento em plataformas LCNC por qualquer perfil de desenvolvedor. O envolvimento de citizen developers ou de Shadow IT é registrado como atributo e analisado na RQ2."),
    ("CI3", "Inclusão", "Publicado de janeiro de 2022 até a data da busca."),
    ("CI4", "Inclusão", "Traz evidência: estudo empírico (estudo de caso, survey, experimento ou análise de aplicações e plataformas), proposta com avaliação (ferramenta ou framework) ou relato técnico estruturado da indústria."),
    ("CI5", "Inclusão", "Texto em inglês ou português."),
    ("CE1", "Exclusão", "Duplicata, ou versão menos completa de um estudo já incluído (conferência e periódico estendido: fica a versão mais completa)."),
    ("CE2", "Exclusão", "Estudo secundário ou terciário. Não entra na síntese, mas suas referências alimentam o snowballing e o contexto."),
    ("CE3", "Exclusão", "Resumo estendido, pôster ou texto com menos de 4 páginas, editorial, tutorial de ferramenta ou apresentação sem dados."),
    ("CE4", "Exclusão", "LCNC ou segurança citados apenas de passagem, sem análise."),
    ("CE5", "Exclusão", "Texto integral inacessível após tentativa pela biblioteca institucional e contato com os autores."),
    ("CE6", "Exclusão", "Literatura cinzenta sem organização ou autoria identificável, ou sem descrição do método que gerou os achados."),
    ("CE7", "Exclusão", "Não revisado por pares, exceto literatura cinzenta que atenda CI4 e não incorra em CE6."),
]
for i, h in enumerate(["ID", "Tipo", "Critério"], start=1):
    wc.cell(row=3, column=i, value=h)
style_header(wc, 3, 3)
for j, (a, b, c_) in enumerate(crit, start=4):
    for i, v in enumerate([a, b, c_], start=1):
        cell = wc.cell(row=j, column=i, value=v)
        cell.font = f_norm
        cell.alignment = wrap_top
        cell.border = border
    wc.row_dimensions[j].height = 42
wc.column_dimensions["A"].width = 8
wc.column_dimensions["B"].width = 12
wc.column_dimensions["C"].width = 110
wc.cell(row=4 + len(crit) + 1, column=1, value="Nota: ao excluir por não atender a um critério de inclusão, registre CIx. Na triagem de título e resumo, aplique os critérios de forma liberal: na dúvida razoável, marque Talvez.").font = f_norm

# =====================================================================
# 3. Registro de busca
# =====================================================================
wr = wb.create_sheet("Registro de busca")
wr["A1"] = "Registro das buscas (pasta /busca do pacote de replicação)"
wr["A1"].font = f_title

F1s = '("All Metadata":"low-code" OR "All Metadata":"low code" OR "All Metadata":"no-code" OR "All Metadata":"no code" OR "All Metadata":LCNC OR "All Metadata":LCDP)'
F2s = '("All Metadata":"citizen developer" OR "All Metadata":"citizen development" OR "All Metadata":"end-user developer" OR "All Metadata":"end-user development" OR "All Metadata":"business user" OR "All Metadata":"non-professional developer" OR "All Metadata":"shadow IT")'
F3s = '("All Metadata":secur* OR "All Metadata":vulnerab* OR "All Metadata":threat* OR "All Metadata":risk* OR "All Metadata":privacy OR "All Metadata":"data leak" OR "All Metadata":"data leakage" OR "All Metadata":"data breach" OR "All Metadata":"access control" OR "All Metadata":compliance OR "All Metadata":governance OR "All Metadata":audit*)'
F3r = '("All Metadata":secur* OR "All Metadata":vulnerab* OR "All Metadata":threat* OR "All Metadata":privacy OR "All Metadata":"data leak" OR "All Metadata":"data leakage" OR "All Metadata":"data breach" OR "All Metadata":"access control")'
F4s = '("All Metadata":"AI-assisted development" OR "All Metadata":"AI-driven development" OR "All Metadata":"AI pair programming" OR "All Metadata":"AI code generation" OR "All Metadata":"generative AI" OR "All Metadata":"large language model" OR "All Metadata":LLM OR "All Metadata":Copilot)'

head = ["Busca", "Base", "Data", "Filtros", "String (Command Search)", "Resultados", "Observação"]
for i, h in enumerate(head, start=1):
    wr.cell(row=3, column=i, value=h)
style_header(wr, 3, len(head))
DATA_PILOTO = "04/11/2026 (confirmar)"
rows = [
    ("A (F1 AND F3)", "IEEE Xplore", DATA_PILOTO, "Ano 2022 a 2026", f"({F1s} AND {F3s})", 217, "Busca definitiva proposta para a IEEE."),
    ("B (F1 AND F2 AND F3)", "IEEE Xplore", DATA_PILOTO, "Confirmar o filtro de ano", f"({F1s} AND {F2s} AND {F3s})", 14, "Subconjunto da A. Usada só para dimensionar."),
    ("C (F1 AND F3 AND F4)", "IEEE Xplore", DATA_PILOTO, "Confirmar o filtro de ano", f"({F1s} AND {F3s} AND {F4s})", 39, "Subconjunto da A. Material para a RQ5."),
    ("Teste de ruído (A sem risk*, compliance, governance, audit*)", "IEEE Xplore", DATA_PILOTO, "Confirmar o filtro de ano", f"({F1s} AND {F3r})", 206, "Remover os quatro termos eliminaria 11 registros (cerca de 5%)."),
    ("F2 isolada", "IEEE Xplore", DATA_PILOTO, "Ano 2022 a 2026", F2s, 122, "Faceta isolada, não é busca do protocolo."),
    ("F4 isolada", "IEEE Xplore", DATA_PILOTO, "Ano 2022 a 2026", F4s, 35230, "Faceta isolada, não é busca do protocolo."),
]
for j, row in enumerate(rows, start=4):
    for i, v in enumerate(row, start=1):
        cell = wr.cell(row=j, column=i, value=v)
        cell.font = f_norm
        cell.alignment = wrap_top
        cell.border = border
        if i == 6:
            cell.number_format = "#,##0"
    wr.row_dimensions[j].height = 60
jx = 4 + len(rows)
exp = ("Exportação CSV da busca A", "IEEE Xplore", "05/11/2026 19:31 (nome do arquivo)", "—", "Export > Citations > CSV", N,
       "A página de resultados mostrou 217 na busca do piloto. O arquivo tem " + str(N) + " registros (diferença de 13). Verificar a contagem atual e a distribuição por tipo de conteúdo no painel da IEEE.")
for i, v in enumerate(exp, start=1):
    cell = wr.cell(row=jx, column=i, value=v)
    cell.font = f_bold if i == 1 else f_norm
    cell.alignment = wrap_top
    cell.border = border
    cell.fill = fill_input
    if i == 6:
        cell.number_format = "#,##0"
wr.row_dimensions[jx].height = 60
widths = [34, 14, 22, 22, 90, 12, 50]
for i, w in enumerate(widths, start=1):
    wr.column_dimensions[get_column_letter(i)].width = w
wr.cell(row=jx + 2, column=1, value="Linhas amarelas: a investigar ou preencher. As demais bases (Scopus, ACM DL, ScienceDirect, SpringerLink) ainda não foram rodadas.").font = f_norm
wr.freeze_panes = "A4"

# =====================================================================
# 4 e 5. Triagem R1 / R2
# =====================================================================
cols = ["ID", "Título", "Ano", "Veículo", "Tipo", "Resumo", "Palavras-chave do autor", "DOI", "Piloto",
        "Citizen developer (F2)", "IA (F4)", "Alerta", "Decisão", "Critério", "Observações"]
colw = [11, 48, 7, 34, 18, 90, 34, 28, 8, 12, 8, 36, 12, 10, 40]
DEC_COL = cols.index("Decisão") + 1      # 13 = M
CRIT_COL = cols.index("Critério") + 1    # 14 = N

def build_triagem(name):
    w = wb.create_sheet(name)
    for i, h in enumerate(cols, start=1):
        w.cell(row=1, column=i, value=h)
    style_header(w, 1, len(cols))
    w.row_dimensions[1].height = 32
    for k, r_ in df.iterrows():
        rr = k + 2
        vals = [
            r_["ID"], r_["Document Title"], int(r_["Publication Year"]), r_["Publication Title"],
            r_["Document Identifier"], r_["Abstract"], r_["Author Keywords"], r_["DOI"], r_["Piloto"],
            "Sim" if r_["f2"] else "Não", "Sim" if r_["f4"] else "Não", r_["Alerta"], None, None, None,
        ]
        for i, v in enumerate(vals, start=1):
            cell = w.cell(row=rr, column=i, value=v)
            cell.font = f_norm
            cell.alignment = center_top if i in (1, 3, 9, 10, 11) else wrap_top
            cell.border = border
            if i >= DEC_COL:
                cell.fill = fill_input
        w.row_dimensions[rr].height = 105
    for i, wd in enumerate(colw, start=1):
        w.column_dimensions[get_column_letter(i)].width = wd
    dv1 = DataValidation(type="list", formula1='"Incluir,Talvez,Excluir"', allow_blank=True)
    dv1.error = "Escolha Incluir, Talvez ou Excluir."
    dv1.errorTitle = "Valor inválido"
    dv1.showErrorMessage = True
    dv2 = DataValidation(type="list", formula1='"CE1,CE2,CE3,CE4,CE5,CE6,CE7,CI1,CI2,CI3,CI4,CI5"', allow_blank=True)
    w.add_data_validation(dv1)
    w.add_data_validation(dv2)
    dv1.add(f"{get_column_letter(DEC_COL)}2:{get_column_letter(DEC_COL)}{LAST}")
    dv2.add(f"{get_column_letter(CRIT_COL)}2:{get_column_letter(CRIT_COL)}{LAST}")
    w.freeze_panes = "C2"
    w.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{LAST}"
    return w

build_triagem("Triagem R1")
build_triagem("Triagem R2")
DC = get_column_letter(DEC_COL)   # M
CC = get_column_letter(CRIT_COL)  # N

# =====================================================================
# 6. Consolidado
# =====================================================================
wk = wb.create_sheet("Consolidado")
ck = ["ID", "Título", "Ano", "Tipo", "Piloto", "Alerta", "Citizen developer (F2)", "IA (F4)",
      "Revisor 1", "Revisor 2", "Concordância", "Decisão da triagem 1", "Critério acordado", "Observações do consenso"]
for i, h in enumerate(ck, start=1):
    wk.cell(row=1, column=i, value=h)
style_header(wk, 1, len(ck))
wk.row_dimensions[1].height = 32
for k in range(N):
    rr = k + 2
    f = {
        1: f"='Triagem R1'!A{rr}",
        2: f"='Triagem R1'!B{rr}",
        3: f"='Triagem R1'!C{rr}",
        4: f"='Triagem R1'!E{rr}",
        5: f"='Triagem R1'!I{rr}",
        6: f"='Triagem R1'!L{rr}",
        7: f"='Triagem R1'!J{rr}",
        8: f"='Triagem R1'!K{rr}",
        9: f"=IF('Triagem R1'!{DC}{rr}=\"\",\"\",'Triagem R1'!{DC}{rr})",
        10: f"=IF('Triagem R2'!{DC}{rr}=\"\",\"\",'Triagem R2'!{DC}{rr})",
        11: f"=IF(OR(I{rr}=\"\",J{rr}=\"\"),\"\",IF(I{rr}=J{rr},\"Sim\",\"Não\"))",
        12: f"=IF(OR(I{rr}=\"\",J{rr}=\"\"),\"\",IF(AND(I{rr}=\"Excluir\",J{rr}=\"Excluir\"),\"Excluir\",\"Avançar\"))",
    }
    for i in range(1, len(ck) + 1):
        cell = wk.cell(row=rr, column=i, value=f.get(i))
        cell.font = f_norm
        cell.alignment = center_top if i in (1, 3, 5, 7, 8, 9, 10, 11, 12) else wrap_top
        cell.border = border
        if i >= 13:
            cell.fill = fill_input
    wk.row_dimensions[rr].height = 32
for i, wd in enumerate([11, 60, 7, 18, 8, 36, 12, 8, 11, 11, 13, 16, 14, 40], start=1):
    wk.column_dimensions[get_column_letter(i)].width = wd
wk.freeze_panes = "C2"
wk.auto_filter.ref = f"A1:{get_column_letter(len(ck))}{LAST}"
dv3 = DataValidation(type="list", formula1='"CE1,CE2,CE3,CE4,CE5,CE6,CE7,CI1,CI2,CI3,CI4,CI5"', allow_blank=True)
wk.add_data_validation(dv3)
dv3.add(f"M2:M{LAST}")

# =====================================================================
# 7. Kappa
# =====================================================================
wq = wb.create_sheet("Kappa")
wq["A1"] = "Concordância entre revisores (Kappa de Cohen)"
wq["A1"].font = f_title
wq["A2"] = "Calculado sobre as decisões da aba Consolidado (Incluir, Talvez, Excluir). Linhas com um revisor ainda sem decisão não entram."
wq["A2"].font = f_norm
CATS = ["Incluir", "Talvez", "Excluir"]
RNG_I = f"Consolidado!$I$2:$I${LAST}"
RNG_J = f"Consolidado!$J$2:$J${LAST}"
RNG_E = f"Consolidado!$E$2:$E${LAST}"

def block(top, title, pilot_only):
    wq.cell(row=top, column=1, value=title).font = f_bold
    wq.cell(row=top + 1, column=1, value="Revisor 1 (linhas) × Revisor 2 (colunas)")
    wq.cell(row=top + 1, column=1).font = f_norm
    for j, cat in enumerate(CATS, start=2):
        wq.cell(row=top + 2, column=j, value=cat)
    wq.cell(row=top + 2, column=5, value="Total R1")
    wq.cell(row=top + 2, column=1, value="")
    style_header(wq, top + 2, 5)
    for i, cat in enumerate(CATS):
        rr = top + 3 + i
        wq.cell(row=rr, column=1, value=cat).font = f_bold
        for j in range(3):
            col = get_column_letter(2 + j)
            extra = f',{RNG_E},"Sim"' if pilot_only else ""
            wq.cell(row=rr, column=2 + j, value=f"=COUNTIFS({RNG_I},$A{rr},{RNG_J},{col}${top + 2}{extra})")
        wq.cell(row=rr, column=5, value=f"=SUM(B{rr}:D{rr})")
    tr = top + 6
    wq.cell(row=tr, column=1, value="Total R2").font = f_bold
    for j in range(4):
        col = get_column_letter(2 + j)
        wq.cell(row=tr, column=2 + j, value=f"=SUM({col}{top + 3}:{col}{top + 5})")
    for rr in range(top + 3, tr + 1):
        for cc in range(1, 6):
            cell = wq.cell(row=rr, column=cc)
            cell.border = border
            if cc > 1:
                cell.font = f_norm
                cell.alignment = Alignment(horizontal="center")
    base = tr + 2
    lab = [
        ("Registros avaliados pelos dois", f"=E{tr}"),
        ("Concordância observada (Po)", f"=IF(E{tr}=0,\"\",(B{top+3}+C{top+4}+D{top+5})/E{tr})"),
        ("Concordância esperada ao acaso (Pe)", f"=IF(E{tr}=0,\"\",SUMPRODUCT(E{top+3}:E{top+5},B{tr}:D{tr})/E{tr}^2)"),
        ("Kappa de Cohen", f"=IF(OR(E{tr}=0,B{base+2}=\"\"),\"\",IF(B{base+2}=1,\"indefinido (Pe = 1)\",(B{base+1}-B{base+2})/(1-B{base+2})))"),
        ("Leitura (faixas da Aula 02)", f"=IF(ISNUMBER(B{base+3}),IF(B{base+3}<=0.4,\"fraca\",IF(B{base+3}<=0.6,\"moderada\",IF(B{base+3}<=0.8,\"substancial\",\"quase perfeita\"))),\"\")"),
        ("Ação", f"=IF(ISNUMBER(B{base+3}),IF(B{base+3}<0.61,\"Abaixo de 0,61: reunir para esclarecer os critérios e reaplicar em nova amostra.\",\"Aceitável: seguir com a triagem.\"),\"\")"),
    ]
    for i, (a, b) in enumerate(lab):
        wq.cell(row=base + i, column=1, value=a).font = f_bold
        c = wq.cell(row=base + i, column=2, value=b)
        c.font = f_norm
        if i in (1, 2, 3):
            c.number_format = "0.000"
    wq.cell(row=base + 3, column=2).font = f_bold
    return base + len(lab)

end1 = block(4, "Amostra do piloto (20 registros)", True)
end2 = block(end1 + 2, "Todos os registros avaliados", False)
wq.column_dimensions["A"].width = 40
for col in "BCDE":
    wq.column_dimensions[col].width = 16

# ---- resumo da triagem ----
rs = end2 + 2
wq.cell(row=rs, column=1, value="Resumo da triagem 1").font = f_bold
summ = [
    ("Total de registros", f"=COUNTA(Consolidado!$A$2:$A${LAST})"),
    ("Avaliados pelos dois revisores", f"=COUNTIFS({RNG_I},\"<>\",{RNG_J},\"<>\")"),
    ("Concordâncias", f"=COUNTIF(Consolidado!$K$2:$K${LAST},\"Sim\")"),
    ("Divergências", f"=COUNTIF(Consolidado!$K$2:$K${LAST},\"Não\")"),
    ("Avançam para o texto completo", f"=COUNTIF(Consolidado!$L$2:$L${LAST},\"Avançar\")"),
    ("Excluídos (ambos marcaram Excluir)", f"=COUNTIF(Consolidado!$L$2:$L${LAST},\"Excluir\")"),
]
for i, (a, b) in enumerate(summ, start=1):
    wq.cell(row=rs + i, column=1, value=a).font = f_norm
    wq.cell(row=rs + i, column=2, value=b).font = f_norm

# ordem das abas
order = ["Leia-me", "Critérios", "Registro de busca", "Triagem R1", "Triagem R2", "Consolidado", "Kappa"]
wb._sheets = [wb[n] for n in order]
wb.save(OUT)
print("salvo", OUT, "| registros:", N, "| piloto:", sum(df.Piloto == "Sim"),
      "| F2:", int(df.f2.sum()), "| F4:", int(df.f4.sum()), "| secundarios:", int(df.sec.sum()),
      "| com alerta:", int((df.Alerta != "").sum()))
