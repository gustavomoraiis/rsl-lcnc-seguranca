# Protocolo de RSL V4 — Riscos e Desafios de Segurança em Low-Code/No-Code por Citizen Developers

Oct 8, 2026 · @Gustavo

Alunos:

- Gabriel Pereira do Carmo, R.A. 2864550
- Gustavo Henrique Morais da Silva, R.A. 2895102
- Lucas Beluomini, R.A. 1817876
- Samuel Costa Ney, R.A. 2331608

## Resumo estruturado

**Contexto.** Plataformas Low-Code/No-Code (LCNC) permitem que profissionais de negócio, os *citizen developers*, construam sistemas integrados a dados corporativos, muitas vezes fora da supervisão da TI (Shadow IT).

**Objetivo.** Mapear e analisar criticamente como a literatura científica diagnostica falhas de segurança nesse cenário, e consolidar as estratégias de mitigação, as ferramentas de auditoria automatizada e os arcabouços de governança propostos.

**Método.** Revisão Sistemática da Literatura (RSL) segundo Kitchenham (2004), com busca híbrida (base digital IEEE Xplore e *snowballing* de Wohlin, 2014), triagem liberal em dois estágios, avaliação de qualidade e síntese temática, cobrindo os últimos quatro anos. Os resultados alimentam uma segunda fase, de estudo de caso em empresas, que valida as boas práticas e origina um guia de desenvolvimento seguro, homologado por uma consultoria de segurança, local ou terceirizada.

**Resultados e conclusão.** A síntese e as conclusões serão apresentadas após a condução da revisão. Até esta versão, a triagem dos 204 registros exportados da IEEE Xplore levou 27 estudos à leitura integral e 9 à seleção provisória (seção 7.3).

## 1. Contexto e Motivação

A adoção de plataformas Low-Code/No-Code (LCNC) reduziu a barreira técnica do desenvolvimento e deu a profissionais de áreas de negócio autonomia para projetar, implementar e integrar sistemas a bancos de dados corporativos em pouco tempo.

Esse movimento acontece com frequência à margem da supervisão do departamento de TI, alimentando o fenômeno conhecido como Shadow IT. Os *citizen developers* costumam não ter formação sólida em arquitetura de sistemas, automação de testes ou diretrizes de código seguro, como as publicadas pela OWASP.

**Problema investigado.** O custo de segurança associado a essa agilidade: o processo tende a priorizar a funcionalidade em detrimento da resiliência.

**Hipótese de trabalho do grupo.** O uso de ferramentas LCNC por não-especialistas negligencia pilares críticos, como controle de acesso, sanitização de dados e criptografia, e introduz vulnerabilidades estruturais silenciosas que ampliam a superfície de ataque e os riscos de conformidade e vazamento de dados.

A hipótese orienta o interesse da revisão, mas não pode orientar a seleção de estudos: nenhum artigo é excluído por contrariar a hipótese (regra fundamental dos critérios de exclusão, seção 6).

**Ampliação do escopo.** O uso de IA no desenvolvimento (assistido por IA, orientado por IA e *AI pair programming*) pode agravar ou mitigar esses riscos, e um estudo de campo em empresas pode validar as boas práticas encontradas. A RSL (seções 1 a 12) é a fase 1 e o estudo de campo (seção 13) é a fase 2.

## 2. Trabalhos Relacionados e Justificativa de Escopo

Existe ao menos uma RSL recente sobre o tema: [Assessing Security Risks in Low-Code Development Platforms: A Systematic Literature Review](https://ieeexplore.ieee.org/abstract/document/11025368) (ICATC 2024, publicada online em 2025). O novo estudo se justifica por avanço temporal, lacuna de escopo e divergência metodológica. A comparação abaixo se baseia nas informações do resumo do artigo.

| Dimensão | RSL IEEE (ICATC 2024) | Esta RSL |
| --- | --- | --- |
| Janela temporal | Não informada no resumo | 2022 a 2026 |
| Bases e método de busca | PRISMA com 27 estudos; as bases não aparecem no resumo | IEEE Xplore e snowballing |
| Foco no perfil do desenvolvedor | Cita citizen developers e desenvolvedores amadores sem prática de código seguro | *Citizen developers* e Shadow IT |
| Cobertura de mitigação, auditoria automatizada e governança | Classifica riscos de sete plataformas e avalia estratégias de mitigação; auditoria automatizada e arcabouços de governança não aparecem no resumo | Diagnóstico e estratégias de mitigação, ferramentas de auditoria e arcabouços de governança |
| Avaliação de qualidade dos estudos | Não informada no resumo | Checklist com pontuação (seção 8) |

A busca exploratória realizada para este protocolo localizou outros trabalhos próximos, que servem de contexto e de candidatos à primeira triagem.

| Trabalho | Tipo | Foco segundo o resumo | Ano |
| --- | --- | --- | --- |
| [Lourenço, Gasiba e Pinto-Albuquerque: You are doing it wrong](https://ciencia.iscte-iul.pt/publications/you-are-doing-it-wrong-on-vulnerabilities-in-low-code-development-platforms/98268?lang=en) | Artigo de conferência (CYBER 2023) | Vulnerabilidades em aplicações LCDP sob três perspectivas (plataforma, desenvolvedor e plugins), com base em literatura e entrevistas com especialistas | 2023 |
| [Balamurugan et al.: Auditing Low-Code and No-Code Platforms: Securing Citizen Development](https://irma-international.org/chapter/auditing-low-code-and-no-code-platforms-securing-citizen-development/333178) | Capítulo de livro | Riscos, ameaças e controles de mitigação para auditoria de plataformas LCNC | 2023 |

O estudo de Lourenço et al. usou uma revisão sistemática simplificada (*lightweight*) a partir do método de Kitchenham, o que reforça a necessidade de uma revisão com protocolo completo.

## 3. Objetivo e Questões de Pesquisa

O objetivo segue o template de metas de Wohlin et al. (2024):

- **Analisar** a literatura acadêmica sobre segurança em aplicações LCNC
- **com o propósito de** caracterizar e sintetizar o que se sabe
- **com respeito a** vulnerabilidades, fatores de risco e estratégias de mitigação
- **do ponto de vista de** pesquisadores e de profissionais de TI e segurança
- **no contexto de** organizações cujos *citizen developers* constroem sistemas com plataformas LCNC, em estudos de 2022 a 2026.

As cinco questões abaixo são fechadas e cada uma é respondida por campos específicos do formulário de extração (seção 9).

| ID | Questão de pesquisa | Tipo de questão | Produto esperado |
| --- | --- | --- | --- |
| RQ1 | Que tipos de vulnerabilidades e riscos de segurança são reportados em aplicações desenvolvidas em plataformas LCNC? | Frequência e ocorrência | Taxonomia de vulnerabilidades enquadrada no MITRE CWE e mapeada para o OWASP Top 10, com contagem de estudos por categoria |
| RQ2 | Que fatores de plataforma, de perfil do desenvolvedor e organizacionais (como Shadow IT) são associados à introdução dessas vulnerabilidades? | Fatores de custo e risco | Mapa de fatores causais, com o papel do *citizen developer* em destaque |
| RQ3 | Que estratégias de mitigação, ferramentas de auditoria automatizada e arcabouços de governança são propostos, e que evidência sustenta sua eficácia? | Efeitos de intervenções | Catálogo de soluções com nível de evidência |
| RQ4 | Que métodos de pesquisa e níveis de evidência sustentam os achados da área, e que lacunas permanecem? | Validação de modelos e hipóteses | Distribuição por tipo de estudo e lista de lacunas |
| RQ5 | Que riscos de segurança adicionais o uso de IA no desenvolvimento (assistido ou orientado por IA) introduz em aplicações LCNC, e como a literatura propõe tratá-los? | Fatores de custo e risco | Catálogo de riscos específicos de IA e das mitigações associadas |

## 4. Arcabouço PICOC

O PICOC delimita a pergunta e alimenta os critérios de inclusão e a string de busca.

| Elemento | Definição neste estudo |
| --- | --- |
| População | Desenvolvedores sem formação técnica formal em engenharia de software (*citizen developers*, desenvolvedores de usuário final) e as organizações que os empregam |
| Intervenção | Desenvolvimento de aplicações em plataformas Low-Code/No-Code, incluindo integração com bancos de dados e sistemas corporativos e o uso de IA generativa no desenvolvimento (assistido ou orientado por IA) |
| Comparação | Desenvolvimento profissional guiado por práticas de código seguro (por exemplo, OWASP). Quando o estudo não traz comparação, o campo fica em branco e o estudo continua elegível |
| Resultados | Vulnerabilidades introduzidas (controle de acesso, sanitização de dados, criptografia), ampliação da superfície de ataque, riscos de conformidade e vazamento de dados, e eficácia de estratégias de mitigação, ferramentas de auditoria e arcabouços de governança |
| Contexto | Ambientes organizacionais e corporativos, incluindo Shadow IT, em estudos publicados de 2022 a 2026 |

## 5. Estratégia de Busca

A busca é híbrida: a base IEEE Xplore forma um conjunto inicial robusto e o snowballing o completa. O objetivo é maximizar a sensibilidade (recall), aceitando mais triagem manual.

### 5.1 Fontes

| Fonte | Papel | Observação |
| --- | --- | --- |
| Scopus | Não utilizada na busca | Fora do escopo desta revisão |
| IEEE Xplore | Única base da busca | Cobre computação e segurança. Única base consultada na busca, com a string da seção 5.5 |
| ACM Digital Library | Não utilizada na busca | Fora do escopo desta revisão |
| Google Scholar | Complementar | Recurso "Citado por" no *forward snowballing* |

### 5.2 String de busca por facetas

Sinônimos dentro de cada faceta ligados por OR, facetas ligadas por AND. O operador NOT não é usado.

| Faceta | Termos |
| --- | --- |
| F1. Plataforma | "low-code", "low code", "no-code", "no code", LCNC, LCDP |
| F2. Perfil e contexto | "citizen developer", "citizen development", "end-user developer", "end-user development", "business user", "non-professional developer", "shadow IT" |
| F3. Segurança | secur\*, vulnerab\*, threat\*, risk\*, privacy, "data leak", "data leakage", "data breach", "access control", compliance, governance, audit\* |
| F4. IA no desenvolvimento (opcional) | "AI-assisted development", "AI-driven development", "AI pair programming", "AI code generation", "generative AI", "large language model", LLM, Copilot |

A busca definitiva é a A. As variantes B e C são subconjuntos dela: foram usadas no piloto para dimensionar o material e, na triagem, marcam os registros com perfil (F2) ou IA (F4):

- **Busca A, de alta sensibilidade:** F1 AND F3
- **Busca B, de alta precisão:** F1 AND F2 AND F3

**Busca C, complementar para a RQ5:** F1 AND F3 AND F4. A faceta F4 não é obrigatória nas buscas A e B, porque a IA é registrada como atributo de extração. A busca C garante sensibilidade sobre estudos que tratam especificamente de IA.

A hipótese é que muita literatura de segurança em LCNC não usa o termo *citizen developer* no título ou no resumo, de modo que tornar F2 obrigatória pode reduzir demais a sensibilidade. O piloto na IEEE Xplore (seção 5.5) sustenta essa escolha.

Busca A na sintaxe da Command Search da IEEE Xplore, com o campo All Metadata e o filtro de ano de 2022 a 2026 (o desvio em relação a título, resumo e palavras-chave está na seção 5.5):

```text
(("All Metadata":"low-code" OR "All Metadata":"low code" OR "All Metadata":"no-code" OR "All Metadata":"no code" OR "All Metadata":LCNC OR "All Metadata":LCDP) AND ("All Metadata":secur* OR "All Metadata":vulnerab* OR "All Metadata":threat* OR "All Metadata":risk* OR "All Metadata":privacy OR "All Metadata":"data leak" OR "All Metadata":"data leakage" OR "All Metadata":"data breach" OR "All Metadata":"access control" OR "All Metadata":compliance OR "All Metadata":governance OR "All Metadata":audit*))
```

A string na sintaxe da IEEE Xplore, com a data exata da extração e o número de resultados, é registrada na pasta /search do pacote de replicação (seção 12).

### 5.3 Calibração com o Quasi-Gold Standard

O conjunto de controle reúne estudos indexados na IEEE Xplore: a revisão sistemática de Hathnagoda e Wickramarachchi (ICATC 2024, publicada na IEEE Xplore em 2025, DOI 10.1109/ICATC64549.2024.11025368; primeira linha da tabela) e os nove estudos incluídos na triagem 2 (seção 7.3). A string só é aprovada quando recupera 100% desse conjunto, e a busca A recuperou os dez estudos. Esse resultado é em parte circular, porque os nove estudos saíram da própria string, e por isso não prova sensibilidade. A sensibilidade é medida depois do snowballing (seção 5.4): todo estudo elegível indexado na IEEE Xplore que o snowballing encontrar e que não estiver entre os 204 registros da busca A conta como falha de recuperação, e a taxa de recuperação é relatada no relatório final. Se houver falhas, os termos ausentes do título e do resumo do estudo entram numa nova variante da string, e a busca é refeita e registrada.

| Candidato | Tipo | Observação |
| --- | --- | --- |
| [Assessing Security Risks in Low-Code Development Platforms: A Systematic Literature Review](https://ieeexplore.ieee.org/abstract/document/11025368) | Estudo secundário | Controle da string, recuperado pela busca A. Fica fora da síntese, e suas referências alimentam o *backward snowballing* |
| [Digital Transformation with Low-Code and No-Code Platforms](https://www.researchgate.net/publication/392434106_Digital_Transformation_with_Low-Code_and_No-Code_Platforms) | Tipo não confirmado | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. O título sugere escopo amplo; a relação com segurança não está estabelecida. |
| [Low-code Development Platform Usage: Towards Bringing Citizen Development and Enterprise IT into Harmony](https://www.semanticscholar.org/paper/Low-code-Development-Platform-Usage%3A-Towards-and-IT-Hintsch-Staegemann/f774f039065df286b7a7d9f2f1c772e38dc272dd) | Tipo não confirmado | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. Ano de publicação possivelmente anterior a 2022; conteúdo de segurança não estabelecido. |
| [Lourenço et al., You are doing it wrong](https://ciencia.iscte-iul.pt/publications/you-are-doing-it-wrong-on-vulnerabilities-in-low-code-development-platforms/98268?lang=en) | Artigo de conferência, 2023 | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. O repositório informa que o estudo não está indexado na Scopus nem na Web of Science. |
| [Balamurugan et al., Auditing Low-Code and No-Code Platforms](https://irma-international.org/chapter/auditing-low-code-and-no-code-platforms-securing-citizen-development/333178) | Capítulo de livro, 2023 | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. Capítulo de livro, sujeito aos critérios de exclusão da seção 6. |
| [Sedrakyan, Iacob e Hillegersberg, Towards LowDevSecOps Framework for Low-Code Development](https://dl.acm.org/doi/pdf/10.1145/3652620.3688335) | Proposta de arcabouço, MODELS 2024 (anais complementares) | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. Trata de segurança para citizen developers e propõe mitigação, segundo título e resumo. |
| [Akbar, Rafi e Khan, Low-Code Paradox in DevOps: Security and Governance Insights from Practitioners](https://conf.researchr.org/details/ease-2026/secure-software-2026-papers/9/Low-Code-Paradox-in-DevOps-Security-and-Governance-Insights-from-Practitioners) | Estudo qualitativo (12 entrevistas), workshop SSE-26 no EASE 2026 | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. Apresentação de 15 minutos em workshop. Por ser de 2026, testa o limite do *forward snowballing*. |
| [Security Challenges in the Low-Code/No-Code Era: Risks and Mitigation Strategies](https://www.researchgate.net/publication/396137363_Security_Challenges_in_the_Low-CodeNo-Code_Era_Risks_and_Mitigation_Strategies) | Tipo não verificado | Fora do controle: não consta nos resultados da IEEE Xplore. Entra como trabalho relacionado e semente de snowballing. Metadados (tipo, ano, autores e método) não verificados. |

A tabela lista os candidatos das versões anteriores do protocolo. Só a primeira linha está indexada na IEEE Xplore e, por isso, só ela testa a string. As demais saem do conjunto de controle, mas seguem úteis como trabalhos relacionados e sementes do snowballing. Com os nove estudos incluídos na triagem 2, o conjunto de controle chega a dez estudos, a meta do protocolo. A lista de referências dessa RSL foi examinada como fonte independente para ampliar o conjunto. Das 27 referências, 17 são de 2022 a 2026, e nenhuma consta nos 204 registros da busca A. As verificações dirigidas não localizaram essas referências na IEEE Xplore, porque são dissertações, livros e artigos de periódicos de outras editoras e anais da IARIA. A lista, portanto, não aponta nenhuma falha de recuperação da string, e o conjunto de controle permanece com dez estudos. Essas referências seguem como sementes do backward snowballing.

A mesma busca encontrou revisões próximas que não servem de controle da string, porque o resumo não trata de segurança, mas podem entrar na seção 2 como trabalhos relacionados: Ajimati, Carroll e Maher (2025, *Journal of Systems and Software*), revisão sobre adoção de LCNC e citizen development que cobre publicações de 2017 a 2023, e Raković et al. (2025), revisão sobre definição, motivadores e inibidores de LCNC.

### 5.4 Snowballing

O procedimento segue Wohlin (2014).

1. **Start set:** estudos incluídos após a triagem dos resultados da IEEE Xplore, de 10 a 30 e diversos em grupos de pesquisa, países, veículos e anos.
2. **Backward:** examinar as referências de cada estudo incluído, lendo o parágrafo em que a referência é citada.
3. **Forward:** listar os estudos que citam cada incluído, pelo "Citado por" do Google Scholar.
4. **Iterar:** cada iteração se aplica só aos estudos novos da anterior. O processo para quando uma iteração inteira não inclui nenhum estudo novo.

Estudos muito recentes ainda não acumularam citações e ficam invisíveis ao *forward snowballing*. Esse limite, apontado por Badampudi et al. (2015), entra nas ameaças à validade.

### 5.5 Piloto na IEEE Xplore (4 de novembro de 2026)

O piloto usou a Command Search da IEEE Xplore com o campo `All Metadata` e o filtro de ano de 2022 a 2026. O filtro de ano aparece nos registros das buscas A, F2 e F4. O campo `All Metadata` abrange mais campos do que título, resumo e palavras-chave, o que é um desvio em relação à seção 5.2, adotado porque a restrição a três campos exigiria repetir o prefixo em cada termo.

| Busca | Composição | Resultados |
| --- | --- | --- |
| A | F1 AND F3 | 217 |
| B | F1 AND F2 AND F3 | 14 |
| C | F1 AND F3 AND F4 | 39 |
| Teste de ruído | A sem risk\*, compliance, governance e audit\* | 206 |
| F2 isolada | Só a faceta de perfil e contexto | 122 |
| F4 isolada | Só a faceta de IA | 35.230 |

Leitura dos números:

- Tornar F2 obrigatória (busca B) manteria só 14 dos 217 registros da busca A, cerca de 6%. Isso sustenta a hipótese da seção 5.2 de que boa parte da literatura de segurança em LCNC não usa o termo *citizen developer* no título ou no resumo.
- A busca C reúne 39 registros, cerca de 18% da A, o que indica material disponível para a RQ5.
- Remover os quatro termos mais amplos eliminaria só 11 registros, cerca de 5%, de modo que o ruído não é o problema principal. Como *governance*, *compliance* e *audit* se ligam à RQ3, a proposta é manter a string original.
- Como B e C são subconjuntos de A, a busca definitiva na IEEE é a A, e os registros que atendem F2 ou F4 são marcados na triagem.

Decisões do grupo: manter a string da seção 5.2, não filtrar por tipo de conteúdo (livros, cursos e revistas são avaliados na triagem pelos critérios da seção 6) e usar um teto de 600 registros após a remoção de duplicatas, que a busca A na IEEE atende com folga. A IEEE Xplore é a única base da busca.

## 6. Critérios de Inclusão e Exclusão

Os critérios derivam do PICOC e são aplicados de forma idêntica por todos os revisores. A regra fundamental é que nenhum estudo é excluído por ter resultados que contrariem a hipótese do grupo.

| ID | Critério de inclusão |
| --- | --- |
| CI1 | Aborda segurança (vulnerabilidades, riscos, ameaças, privacidade, conformidade ou governança de segurança) em aplicações ou plataformas LCNC |
| CI2 | Trata de desenvolvimento em plataformas LCNC por qualquer perfil de desenvolvedor. O envolvimento de *citizen developers* ou de Shadow IT é registrado como atributo e analisado na RQ2 |
| CI3 | Publicado de janeiro de 2022 até a data da busca, registrada no protocolo |
| CI4 | Traz evidência: estudo empírico (estudo de caso, survey, experimento ou análise de aplicações e plataformas), proposta com avaliação (ferramenta ou arcabouço) ou relato de experiência industrial estruturado e revisado por pares |
| CI5 | Texto em inglês ou português |

| ID | Critério de exclusão |
| --- | --- |
| CE1 | Duplicata, ou versão menos completa de um estudo já incluído (conferência e periódico estendido: fica a versão mais completa) |
| CE2 | Estudo secundário ou terciário. Não entra na síntese, mas suas referências alimentam o *snowballing* e o contexto |
| CE3 | Resumo estendido, pôster ou texto com menos de 4 páginas, editorial, tutorial de ferramenta ou apresentação sem dados |
| CE4 | LCNC ou segurança citados apenas de passagem, sem análise |
| CE5 | Texto integral inacessível após tentativa pela biblioteca institucional e contato com os autores |
| CE6 | Não revisado por pares |

Todo estudo excluído na leitura do texto integral entra numa tabela de exclusões com o ID do critério aplicado e uma frase de justificativa.

## 7. Processo de Seleção

A seleção segue um funil em estágios e o princípio da triagem liberal: na dúvida razoável, o estudo avança, porque é mais fácil excluir depois do que recuperar um estudo perdido.

### 7.1 Estágios

1. **Busca bruta** na IEEE Xplore e no *snowballing*, com exportação em RIS, BibTeX ou CSV.
2. **Remoção de duplicatas** com gerenciador de referências (por exemplo Zotero ou Mendeley), conferindo por DOI e título.
3. **Triagem 1, título e resumo.** Cada revisor marca Incluir, Talvez ou Excluir. O estudo só sai se ambos marcarem Excluir.
4. **Triagem 2, texto integral.** Decisão final de elegibilidade, com registro do critério e da justificativa de cada exclusão.
5. **Avaliação de qualidade** dos estudos elegíveis (seção 8).
6. **Conjunto final** de estudos incluídos, que segue para a extração.

### 7.2 Concordância entre revisores

Dois revisores aplicam os critérios de forma independente e cega sobre a mesma amostra. Antes da triagem completa, um piloto com 10 a 20 estudos calibra a compreensão dos critérios. A concordância é medida pelo coeficiente Kappa de Cohen, que desconta o acaso da concordância percentual simples:

**κ = (Po − Pe) / (1 − Pe)**

Po é a proporção observada de concordância e Pe a proporção esperada por acaso. As faixas de leitura adotadas são:

- abaixo de 0,40: concordância fraca
- de 0,41 a 0,60: moderada
- de 0,61 a 0,80: substancial, o mínimo aceitável para uma RSL
- de 0,81 a 1,00: quase perfeita

Se o Kappa ficar abaixo de 0,61, o grupo se reúne para esclarecer os critérios e reaplica sobre uma nova amostra. Divergências individuais são resolvidas em sessão de consenso ou por um terceiro membro. O cálculo do Kappa na triagem 1 usa uma amostra de ao menos 20% dos registros.

Cada decisão fica numa planilha por estudo, com colunas para o voto de cada revisor, a decisão final, o critério aplicado e a justificativa.

Estado nesta versão: o Kappa não foi calculado na triagem 1, cuja decisão final vem da pré-triagem assistida por IA (seção 7.3). A dupla triagem humana independente e o cálculo do Kappa serão desenvolvidos em uma etapa futura do trabalho.

### 7.3 Resultado das triagens 1 e 2

A busca A exportada da IEEE Xplore tem 204 registros. O piloto exibiu 217 resultados na página da IEEE Xplore e a exportação gerou 204, que são a base da triagem. A triagem 1 foi feita por uma pré-triagem assistida por IA (seção 11.1): o modelo leu título, resumo e palavras-chave de cada registro e propôs decisão e critério, e essa proposta foi adotada como a decisão da triagem 1.

O resultado da pré-triagem foi de 4 registros Incluir, 23 Talvez e 177 Excluir. Avançam para o texto completo os 27 registros Incluir e Talvez. Entre os excluídos, os critérios mais frequentes foram CI1 (78 registros, segurança fora do foco), CI2 (36, não é LCNC), CE4 (30), CE3 (25, livros-guia e capítulos de livro), CE2 (5, estudos secundários) e CI4 (3, normas IEEE). Boa parte das exclusões por CI2 vem de termos como low code rate e low code coverage, que a string captura fora de LCNC.

O Kappa da seção 7.2 não foi medido na triagem 1, porque não houve dupla triagem humana independente. A conferência humana dos registros e o cálculo do Kappa serão desenvolvidos em uma etapa futura, e a ausência dessa medida entra nas ameaças à validade (seção 11.2).

**Triagem 2 (texto completo).** Os 27 registros que avançaram tiveram o PDF obtido e lido na íntegra. A proposta de decisão, feita com apoio de IA, foi de 9 estudos incluídos e 18 excluídos. Entre os excluídos, 6 saíram por CI1 (segurança fora do foco), 6 por CE4 (segurança ou LCNC citados só de passagem), 3 por CI4 (sem evidência), 2 por CE2 (estudos secundários, mantidos como fonte de snowballing) e 1 por CI2 (não trata de desenvolvimento LCNC). Seis dos nove incluídos são limítrofes, porque segurança é um entre vários temas analisados, e entram na sessão de consenso dos revisores humanos.

Estudos incluídos na triagem 2 (seleção provisória):

- Accelerating Enterprise Application Development Through AI-Enhanced Low-Code Platforms: An Empirical Analysis of Oracle APEX with Generative AI Integration (SoutheastCon 2026). DOI: 10.1109/SoutheastCon63549.2026.11476427
- DevSecOps for Secure and Scalable Citizen Development (IEEE Software, 2026). DOI: 10.1109/MS.2025.3640399
- Low-Code and No-Code Platforms for Linux System Administration: A SWOT Analysis (ACDSA 2026). DOI: 10.1109/ACDSA67686.2026.11467789
- Extending Microsoft Power Platform with Responsible AI: A Model for Trustworthy Automation (ASIANCON 2025). DOI: 10.1109/ASIANCON66527.2025.11281047
- Microservices-Driven Automation in Full-Stack Development: Bridging Efficiency and Innovation With FSMicroGenerator (IEEE Access, 2025). DOI: 10.1109/ACCESS.2025.3589285
- Practitioners’ Perceptions on the Adoption of Low Code Development Platforms (IEEE Access, 2023). DOI: 10.1109/ACCESS.2023.3258539
- Research on State Data Mining Technology of Primary and Distribution Collaborative Grid Based on Low Code Credibility (ICNC-FSKD 2023). DOI: 10.1109/ICNC-FSKD59587.2023.10280886
- Assessing the Quality of Low-Code and Model-Driven Engineering Platforms for Engineering IoT Systems (QRS 2022). DOI: 10.1109/QRS57517.2022.00065
- Dynamic Scanning Desensitization of Sensitive Data Based on Low Code Modeling Language Technology (ICKECS 2022). DOI: 10.1109/ICKECS56523.2022.10059731

O número de estudos incluídos (nove) ainda é inferior à meta de 10 estudos verificados. O snowballing a partir deles e das referências dos dois estudos secundários completa o conjunto.

## 8. Avaliação de Qualidade

A avaliação de qualidade (QA) pondera a força da evidência de cada estudo e ajuda a explicar resultados divergentes. Cada questão vale Sim = 1, Parcial = 0,5 ou Não = 0. A nota do estudo é a soma dividida pelo número de questões aplicáveis, para que estudos sem proposta de solução não sejam penalizados pela QA7.

| ID | Questão | Aplica-se a |
| --- | --- | --- |
| QA1 | Os objetivos ou as questões de pesquisa estão claramente declarados? | Todos |
| QA2 | O contexto está descrito: plataforma LCNC, perfil do desenvolvedor e tipo de organização? | Todos |
| QA3 | O método de coleta e de análise está descrito de forma que outro pesquisador possa repetir? | Todos |
| QA4 | As vulnerabilidades ou os riscos apontados têm evidência (casos, dados, análise de aplicações) e não só opinião? | Todos |
| QA5 | Os resultados respondem ao objetivo e são sustentados pelos dados apresentados? | Todos |
| QA6 | Ameaças à validade ou limitações são discutidas? | Todos |
| QA7 | A solução proposta (mitigação, ferramenta ou arcabouço) foi avaliada ou validada? | Só propostas |

Cada estudo também recebe um nível de evidência, conforme a seguinte hierarquia de evidências:

- **Nível 1:** ensaio randomizado em ambiente real
- **Nível 2:** estudo comparativo concorrente, como estudo de caso industrial com grupo de comparação
- **Nível 3:** experimento em ambiente artificial, como laboratório com estudantes
- **Nível 4:** opinião de especialistas e consensos sem validação formal

Como o tema é recente e a literatura empírica tende a ser escassa, a nota de QA é usada como peso na síntese e como base de uma análise de sensibilidade que repete a síntese sem os estudos de menor nota, em vez de eliminar estudos por nota de corte. Cada estudo é avaliado por um revisor e conferido pelo outro.

## 9. Extração de Dados

A extração usa um formulário estruturado, testado antes em 5 estudos para eliminar ambiguidades. Um revisor extrai e o outro confere cada formulário contra o texto integral. O formulário separa o que o autor reporta do que o revisor infere, em colunas distintas.

| Campo | Conteúdo | Alimenta |
| --- | --- | --- |
| Identificação | ID, referência completa, ano, veículo, DOI | Descrição geral |
| Tipo de estudo | Estudo de caso, survey, experimento, análise de aplicações, proposta com avaliação ou relato de experiência industrial | RQ4 |
| Nível de evidência | 1 a 4, conforme a seção 8 | RQ4 |
| Plataforma LCNC | Plataformas e versões estudadas | RQ1, RQ2 |
| Perfil do desenvolvedor | *Citizen developer*, profissional ou não especificado | RQ2 |
| Contexto organizacional | Porte, setor e presença de Shadow IT | RQ2 |
| Vulnerabilidades e riscos | Categoria, descrição e evidência apresentada | RQ1 |
| Fatores causais | Fatores de plataforma, do desenvolvedor e organizacionais | RQ2 |
| Mitigação e governança | Estratégia, ferramenta de auditoria ou arcabouço proposto | RQ3 |
| Evidência de eficácia | Como a solução foi avaliada e com que resultado | RQ3 |
| Nota de QA | Pontuação QA1 a QA7 e nota normalizada | Peso na síntese |
| Observações | Dados reportados pelo autor, separados das inferências do revisor | Todas |
| Uso de IA no desenvolvimento | Se há IA generativa no processo, a modalidade (assistido, orientado ou pair programming) e a ferramenta | RQ5 |
| Riscos e mitigações de IA | Riscos específicos introduzidos pela IA e mitigações propostas, com a evidência apresentada | RQ5 |

O esquema de categorias de vulnerabilidade parte de uma semente inspirada nos pilares da hipótese do grupo e em catálogos como o MITRE CWE e o OWASP Top 10. Cada categoria é enquadrada em um CWE e em um item do OWASP Top 10 quando houver correspondência: controle de acesso e autenticação, validação e sanitização de entrada, criptografia e proteção de dados, exposição e vazamento de dados, configuração insegura e permissões excessivas, integrações e componentes de terceiros, ausência de governança (Shadow IT) e conformidade regulatória. A semente é refinada de forma indutiva a cada lote de estudos lidos, e novas categorias que surgirem dos dados são acrescentadas.

Quando o mesmo estudo aparece em conferência e em periódico estendido, extrai-se a versão mais completa. Dados ausentes ou ambíguos são esclarecidos por e-mail aos autores.

## 10. Plano de Síntese

A síntese será descritiva e temática. Meta-análise não está prevista, porque os estudos esperados usam métricas e desenhos heterogêneos, o que impede agregar tamanhos de efeito.

| Questão | Análise | Apresentação |
| --- | --- | --- |
| RQ1 | Contagem de estudos por categoria de vulnerabilidade, enquadradas no MITRE CWE e no OWASP Top 10, com categorias novas induzidas dos dados quando não houver correspondência | Tabela de frequências e tabela sinóptica com exemplos |
| RQ2 | Agrupamento temático dos fatores causais por plataforma, desenvolvedor e organização, separando estudos que tratam de *citizen developers* | Mapa temático e narrativa por tema |
| RQ3 | Catálogo de estratégias, ferramentas e arcabouços, cruzado com o nível de evidência de sua avaliação | Tabela comparativa por tipo de solução |
| RQ4 | Distribuição por tipo de estudo, nível de evidência e ano | Tabelas e gráficos de frequência, e lista de lacunas |
| RQ5 | Catálogo dos riscos de IA e de suas mitigações, cruzado com o perfil do desenvolvedor e com o nível de evidência | Tabela comparativa e narrativa por tipo de risco |

Três cuidados valem para todas as questões:

- A nota de QA pesa na interpretação, e a síntese é repetida sem os estudos de menor nota para verificar se os achados centrais se sustentam.
- Cada achado é rastreável até o formulário de extração e ao texto integral, formando a cadeia de evidências entre pergunta, dados e conclusão.

## 11. Uso de IA e Ameaças à Validade

### 11.1 Uso de IA no processo

Um modelo de linguagem (LLM) é usado como apoio na pré-triagem de título e resumo (seção 7.3) e, opcionalmente, no pré-preenchimento da extração. Valem as regras a seguir, fundamentadas em evidências da literatura:

- A IA não substitui o julgamento dos revisores humanos nas etapas seguintes. Ela apoia a pré-triagem de título e resumo, a sugestão de sinônimos para a string e o pré-preenchimento da extração. A pré-triagem de título e resumo foi adotada como a decisão da triagem 1, e sua conferência pelos revisores humanos fica para uma etapa futura (seção 7.2).
- A extração assistida usa temperatura 0 e saída em JSON com um campo por item do formulário. Toda divergência entre o humano e o modelo é conferida no texto integral.
- O modelo, a versão, a data, os parâmetros e os prompts são registrados no pacote de replicação, e o uso é declarado na seção de métodos do relatório.
- Textos protegidos por *paywall* não são enviados a APIs de terceiros sem verificar a licença de uso.

A cautela vem do estudo de Felizardo et al. (2024): um LLM extraiu dados de 25 estudos com acurácia geral de 87,83%, mas com 98,60% em itens objetivos (título, autores, ano) e apenas 65,11% em itens ligados às questões de pesquisa, além de 22 dados inventados.

### 11.2 Ameaças à validade

| Tipo | Ameaça | Mitigação |
| --- | --- | --- |
| Busca | Termos omitidos na string, viés de publicação, estudos recentes invisíveis ao *forward snowballing*, restrição de janela temporal e de idioma | Calibração com o conjunto de controle, duas variantes de string, snowballing, registro de datas e strings, e declaração dos limites de janela e idioma |
| Seleção | Subjetividade na leitura dos critérios, viés de confirmação em favor da hipótese e ausência de Kappa entre revisores humanos na triagem 1, cuja decisão veio da pré-triagem assistida por IA | Triagem liberal, sessão de consenso, regra de não excluir por resultado e, em etapa futura, dupla triagem humana cega de uma amostra com Kappa de pelo menos 0,61 |
| Extração | Interpretação ambígua dos dados e mistura entre o que o autor diz e a inferência do revisor | Formulário piloto, conferência por segundo revisor e colunas separadas para dado e inferência |
| Conclusão | Qualidade desigual dos estudos primários e heterogeneidade de métricas | Nota de QA como peso, análise de sensibilidade e rastreabilidade até o texto integral |

Qualquer desvio do protocolo durante a condução é registrado com justificativa e impacto, e relatado na versão final.

## 12. Cronograma, Papéis e Pacote de Replicação

### 12.1 Fases e entregáveis

As fases seguem a ordem prevista pelo método, e cada uma gera um entregável verificável.

| Fase | Entregável |
| --- | --- |
| 1. Fechar o protocolo | Este documento revisado pelo grupo e pelo professor |
| 2. Registrar o protocolo | Versão datada no OSF ou Zenodo, antes de realizar a busca completa |
| 3. Piloto da string | String aprovada com 100% de recuperação do conjunto de controle |
| 4. Busca e duplicatas | Resultados exportados da IEEE Xplore, com data e string, e lista sem duplicatas |
| 5. Triagem 1 e Kappa | Planilha de decisões da triagem 1; o Kappa fica para uma etapa futura |
| 6. Snowballing | Registro de cada iteração até a saturação |
| 7. Triagem 2 | Tabela de exclusões justificadas e lista de estudos elegíveis |
| 8. QA e extração | Formulários de qualidade e de extração preenchidos e conferidos |
| 9. Síntese e relatório | Tabelas de síntese e relatório com ameaças à validade |

### 12.2 Papéis da equipe

São necessários pelo menos dois revisores independentes (R1 e R2), cada um responsável por extrair parte dos estudos e conferir a parte do outro, e um terceiro membro ou o professor para arbitrar divergências.

### 12.3 Pacote de replicação

Todo o material é guardado desde o início numa estrutura que depois permite publicar o pacote no Zenodo, com DOI, junto do relatório:

```text
/protocol     documento do protocolo e suas versões
/search       string da busca, datas de extração e arquivos exportados
/screening    planilha de decisões e tabela de exclusões justificadas
/quality      avaliação de qualidade por estudo
/extraction   formulários de extração preenchidos
/synthesis    categorização final e tabelas de síntese
README.md     como reproduzir cada etapa
LICENSE       termos de reuso
```

## 13. Fase 2: Estudo de Campo e Guia de Desenvolvimento Seguro

A fase 2 leva ao campo o que a RSL encontrar: como empresas reais trabalham com LCNC e com IA, e que boas práticas de segurança aplicam. Ela termina em um guia de desenvolvimento seguro, reavaliado depois de um tempo. Esta seção apresenta o desenho preliminar da fase 2.

### 13.1 Ligação com a RSL

| Saída da RSL | Uso no campo |
| --- | --- |
| RQ1, catálogo de vulnerabilidades | Itens do formulário sobre riscos que as empresas já viveram |
| RQ2, fatores causais | Perguntas sobre quem desenvolve, com que treinamento e com que supervisão da TI |
| RQ3, práticas, ferramentas e governança | Checklist de boas práticas cuja aplicação é verificada em cada empresa |
| RQ5, riscos de IA | Perguntas sobre o uso de IA no desenvolvimento e o tratamento desses riscos |

### 13.2 Desenho do estudo de caso

O estudo é exploratório e descritivo (como as empresas trabalham com LCNC e aplicam práticas de segurança), com um componente de melhoria (o guia), conforme a taxonomia de Runeson e Höst (2009). O desenho é de casos múltiplos: a empresa do pesquisador entra como caso piloto e as demais empresas locais como casos adicionais. Se mais de uma equipe por empresa for estudada, o desenho corresponde ao tipo 4 da matriz de Yin (2017), com múltiplas equipes em múltiplas empresas. Se cada empresa for tratada como um todo, corresponde ao tipo 3. O número de casos depende da viabilidade.

| ID | Pergunta do campo (preliminar) |
| --- | --- |
| C1 | Como as empresas locais adotam LCNC: quem desenvolve, com que supervisão da TI e para quê? |
| C2 | Que práticas de segurança do checklist derivado da RSL as empresas aplicam, e quais não aplicam? |
| C3 | Como a IA é usada no desenvolvimento nessas empresas (assistido ou orientado por IA) e como seus riscos são tratados? |
| C4 | Depois de apresentado o guia, as empresas o consideram aplicável e ele muda alguma prática? |

### 13.3 Coleta de dados

- **Instrumento principal:** formulário de boas práticas de segurança derivado da RSL, aplicado como entrevista estruturada com o responsável técnico. Se o número de empresas for grande, o mesmo formulário pode virar um survey.
- **Perguntas sobre fatos, não opiniões.** Em vez de "a IA ajuda a desenvolver com segurança?", perguntar "no último aplicativo publicado, que partes foram geradas com IA e quem as revisou?". Perguntas de opinião revelam só a crença predominante, não a prática real.
- **Triangulação:** entrevista, análise de artefatos (permissões configuradas, inventário de aplicações, políticas internas) e dois pesquisadores analisando os mesmos dados, quando a empresa autorizar.
- **Piloto:** o formulário é testado antes na empresa do pesquisador. Os dados do piloto são descartados ou analisados à parte.
- **Se houver survey:** convites fechados e opt-in permitem calcular a taxa de resposta, e um lembrete é enviado antes do encerramento do prazo.
- **Cadeia de evidências:** cada conclusão é rastreável até a pergunta, o protocolo, os dados brutos e as tabelas de síntese.

### 13.4 Análise

Respostas abertas passam por codificação aberta e axial até a saturação, e um segundo pesquisador valida uma amostra dos códigos. Itens fechados usam frequências e, em escalas ordinais, mediana e moda. Os casos são comparados entre si, procurando padrões repetidos e diferenças explicáveis.

### 13.5 Guia de desenvolvimento seguro e reavaliação

O guia reúne as boas práticas da RSL e os achados do campo, organizadas por tema: controle de acesso, proteção de dados, criptografia, governança e uso de IA. Depois de um período previamente definido, parte do formulário é aplicada de novo para verificar se as recomendações fazem sentido e foram aplicáveis, comparando com a primeira coleta. Os critérios que definem "fazer sentido" são fixados antes da reavaliação.

**Homologação por consultoria de segurança.** Antes de ser considerado versão final, o guia passa por uma fase de homologação por uma consultoria de segurança, local ou terceirizada, que revisa as recomendações, aponta riscos ou lacunas e confirma se as práticas são tecnicamente adequadas.

### 13.6 Ética e prazo

- **Aprovação do CEP:** pesquisa com pessoas no Brasil exige aprovação via Plataforma Brasil, com protocolo, instrumentos e TCLE submetidos antes da coleta. A tramitação é o maior risco de prazo e pode não caber no calendário da disciplina. Por isso, dentro da disciplina, o campo pode ficar limitado ao planejamento e ao piloto.
- **Confidencialidade:** TCLE antes de qualquer coleta, anonimização de empresas e pessoas, e NDA quando a empresa exigir. Vulnerabilidades encontradas são tratadas como sigilosas e comunicadas à própria empresa.
- **Empresa do pesquisador:** há assimetria de poder entre pesquisador, colegas e gestores. A coleta deve ser conduzida por outro membro do grupo, a participação é voluntária e sem consequência, e a empresa autoriza formalmente o estudo.

### 13.7 Ameaças à validade do campo

| Ameaça | Mitigação |
| --- | --- |
| Empresas escolhidas por conveniência limitam a generalização | Declarar o escopo local e não extrapolar além dele |
| Viés do pesquisador na própria empresa | Segundo pesquisador na análise e caso piloto tratado à parte |
| Desejabilidade social nas respostas sobre segurança | Perguntas factuais, anonimato e artefatos como verificação |
| Fonte única de dados por empresa | Triangulação entre entrevista e artefatos |
| Guia reavaliado por quem ajudou a construí-lo | Declarar o limite e, se possível, incluir uma empresa que não participou da primeira coleta |

### 13.8 Entregáveis e apresentação final

Os entregáveis da fase 2 são o relatório do estudo de campo, o guia de desenvolvimento seguro homologado pela consultoria de segurança e a apresentação final.

## Referências

- Kitchenham, B. (2004). *Procedures for Performing Systematic Reviews.* Keele University Technical Report TR/SE-0401.
- Wohlin, C. (2014). Guidelines for Snowballing in Systematic Literature Studies and a Replication in Software Engineering. *EASE 2014.*
- Badampudi, D., Wohlin, C., Petersen, K. (2015). Experiences from Using Snowballing and Database Searches in Systematic Literature Studies. *EASE 2015.*
- Felizardo, K. R. et al. (2024). Data Extraction for Systematic Mapping Study Using a Large Language Model: a Proof-of-Concept Study in Software Engineering. *ESEM 2024.*
- Wohlin, C. et al. (2024). *Experimentation in Software Engineering.* 2nd ed. Springer.
- Runeson, P., Höst, M. (2009). Guidelines for Conducting and Reporting Case Study Research in Software Engineering. *Empirical Software Engineering* 14(2): 131-164.
- Yin, R. K. (2017). *Case Study Research and Applications: Design and Methods.* 6th ed. Sage.
- Ré, R. Engenharia de Software Empírica: Aula 02, Síntese de Evidências em Engenharia de Software, e Aula 03, Estudos de Caso e Métodos Observacionais. Material da disciplina.
