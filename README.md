# Pacote de replicação: riscos de segurança em plataformas Low-Code/No-Code por *citizen developers* (RSL, 2022–2026)

Material da fase 1 (revisão sistemática da literatura) do trabalho de Engenharia de Software Empírica. A fase 2 (estudo de campo e guia de desenvolvimento seguro) não faz parte deste pacote.

Autores: Gabriel Pereira do Carmo, Gustavo Henrique Morais da Silva, Lucas Beluomini, Samuel Costa Ney.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `protocol/` | Protocolo da RSL (V4, em Markdown) e a versão V2 anterior |
| `search/` | String da busca A (`search_string_A.txt`) e os 204 registros exportados da IEEE Xplore em 5/11/2026 |
| `screening/` | `Triagem_RSL_LCNC.xlsx`: critérios, registro de busca, pré-triagem assistida por IA, decisões, consolidado e aba Kappa (não calculado) |
| `snowballing/` | `Snowballing_RSL_LCNC.xlsx` (iteração 1, *backward*) e os CSV de referências extraídas e candidatos classificados |
| `quality/` | Aponta para a aba QA da planilha de extração |
| `extraction/` | `Extracao_QA_RSL_LCNC.xlsx` (estudos, QA, matrizes RQ1–RQ5, todas as contagens por fórmula) e `notas_de_extracao.md` |
| `synthesis/` | Tabelas de síntese em LaTeX geradas da planilha |
| `article/` | `main.tex`, `refs.bib` e `tabelas/` (compilar com `pdflatex` + `bibtex`) |
| `scripts/` | Geradores das planilhas e das tabelas |

## Como reproduzir

1. **Busca.** Execute `search/search_string_A.txt` na IEEE Xplore (Command Search, filtro de ano 2022–2026). Em 5/11/2026 a página exibiu 217 resultados e a exportação gerou 204 registros (a diferença não foi investigada); o arquivo exportado está em `search/`. Os resultados atuais podem diferir.
2. **Triagem.** `screening/Triagem_RSL_LCNC.xlsx` traz a pré-triagem e a consolidação (27 registros para texto completo). `scripts/build_triagem.py` regera a planilha base a partir do CSV exportado.
3. **Texto completo e *snowballing*.** Nove estudos incluídos da busca A, mais um incluído por *backward snowballing* (Lourenço et al., 2023). Veja `snowballing/Snowballing_RSL_LCNC.xlsx`.
4. **Qualidade e extração.** `python3 scripts/build_extracao.py` gera `extraction/Extracao_QA_RSL_LCNC.xlsx` (recalcule as fórmulas abrindo no Excel/LibreOffice).
5. **Tabelas do artigo.** `python3 scripts/gerar_tabelas.py extraction/Extracao_QA_RSL_LCNC.xlsx article/tabelas`, depois compile `article/main.tex`.

Dependências: Python 3 com `openpyxl` e `pandas`; LaTeX com `babel` (português), `natbib`, `booktabs`, `tikz`.

## Estado e limitações (resumo; detalhes na seção 6 do artigo)

- Base única (IEEE Xplore) e campo *All Metadata*.
- Triagem 1 por pré-triagem assistida por IA, **sem** dupla triagem humana nem Kappa (etapa futura).
- Notas de QA, níveis de evidência e códigos M/P/A pré-preenchidos por IA, **sem** conferência por segundo revisor (etapa futura).
- *Snowballing* incompleto: falta o *forward* (Google Scholar), a iteração 2, a verificação de 16 resumos e a decisão sobre um capítulo de livro inacessível e um candidato da IEEE.
- Conjunto de controle em parte circular.

## Registro do uso de IA (protocolo, seção 11.1)

| Etapa | Modelo e versão | Data | Parâmetros | Prompts |
|---|---|---|---|---|
| Pré-triagem (triagem 1) | Claude Opus 5.5 (Anthropic) | não registrada (a planilha foi gerada em 6/11/2026) | não registrados | não registrados |
| Pré-preenchimento de QA e extração | Claude Opus 5.5 (Anthropic) | nov.–dez. 2026 | padrão da interface | Leitura dos PDFs e preenchimento dos formulários; justificativas em `extraction/notas_de_extracao.md` |

Na pré-triagem, a data exata, os parâmetros e os prompts não foram guardados na hora. A aba "Pré-triagem Claude" de `screening/Triagem_RSL_LCNC.xlsx` registra só que a proposta foi "feita por Claude" a partir do título, do resumo e das palavras-chave, aplicando os critérios da aba Critérios de forma liberal. O modelo e a versão foram informados depois pelos autores.

## Como citar

Preencha após publicar no Zenodo (DOI) e em `CITATION.cff`, se desejado.

## Licença

Dados e documentos: CC BY 4.0. Scripts: MIT. Veja `LICENSE`. Os PDFs dos estudos incluídos não são redistribuídos; use o DOI listado em `extraction/Extracao_QA_RSL_LCNC.xlsx`.
