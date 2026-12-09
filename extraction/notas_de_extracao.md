# Notas de extração (provisório, Claude)
## IEEE-013 Oracle APEX + Select AI (SoutheastCon 2026)
- Tipo: experimento (12 devs profissionais estratificados; 20 analistas de negócio; 1.250 consultas NL2SQL; 140 prompts adversariais). Nível 3.
- Plataforma: Oracle APEX 24.1 + Select AI (GPT-4, Cohere, OCI GenAI). Perfil: devs profissionais (produtividade) e analistas sem SQL (citizen).
- Segurança: RLS/VPD/mascaramento bloquearam 95,7% (6/140 contornos: SQLi via NL 3/50, escalada 1/20, exposição sensível 2/40, exfiltração 0/30). Ataques ofuscados passam mais. Alucinação NL2SQL 4,2% (GPT-4 2,8%). Recusa LLM >98% em prompts óbvios.
- Mitigação: RLS, VPD, masking, auditoria, contexto de esquema. IA: sim (NL2SQL; injeção de prompt; alucinação).
- Limites declarados: 1 experimento, sem comparação APEX com/sem IA, base React assimétrica, amostra exploratória.
- Observação revisor: estatísticas muito fortes (d=8,2; 37x) com n=12; autores independentes. Conferir.
- QA: Q1 S, Q2 P, Q3 P, Q4 S, Q5 P, Q6 S, Q7 S
## IEEE-031 DevSecOps for Secure and Scalable Citizen Development (IEEE Software, publ. dez/2025)
- Tipo: estudo de caso múltiplo industrial (FINBANK, banco alemão, 2022–2025): 42 projetos, 17 unidades, >100 citizen developers, 259 pp. de documentação, 112 h de observação, 151 padrões → 18 ações; triangulação com eventos de praticantes. Nível 3 (sem grupo de comparação; hierarquia do protocolo não prevê esse caso: sinalizar).
- Plataforma: LCDP não nomeada. Perfil: citizen developers (central).
- Riscos: shadow IT/falta de supervisão; segurança de dados e conformidade (DORA, GLBA); escalabilidade/manutenção (indisponibilidade expõe dados). Fatores: falta de guardrails, falta de conhecimento de segurança, limites de detecção da plataforma, autonomia no deploy (2024).
- Mitigação: processo DevSecOps em 4 fases (concepção, inicialização, desenvolvimento, produção), 10 passos; time DevSecOps de 3 (arquiteto, segurança, operações); revisão de segurança no design; revisão técnica antes de produção; aprovação extra no deploy self-service; ambientes separados; treinamento e hackathon.
- Eficácia: 5 projetos (2022) → 42, >50 previstos; sem mudar headcount; usuários de centenas a milhares. Sem métricas de vulnerabilidade.
- IA: só menção final (agentes de IA). Limitações: sem seção de ameaças à validade.
- QA: Q1 P, Q2 S, Q3 P, Q4 P, Q5 P, Q6 N, Q7 P
## IEEE-040 LCNC para administração Linux: análise SWOT (ACDSA 2026)
- Tipo: análise SWOT com dois casos técnicos práticos em n8n (T1 log→alerta Telegram/Sheets; T2 recursos), baseline Bash/Python; medidas de CPU/latência citadas mas sem números. Nível 3 (lab; fraco). Alerta: seção de método contém instrução residual de template ("Authors are encouraged to adjust the reported values to match their actual experimental results") → conferir credibilidade das medidas.
- Plataformas: n8n (foco), Zapier, Make.com. Perfil: administradores de sistemas e equipes de habilidade mista (não é citizen developer central).
- Segurança (RQ4 do estudo): credenciais centralizadas e logs mascarados melhoram higiene de segredos; self-hosting mantém dados on-prem; exigir least privilege para SSH/API, retenção de dados de execução conforme política. Ameaças: credenciais mal configuradas/permissões amplas ampliam raio de explosão; lacunas de conformidade e auditoria (fluxos de dados externos); falha do orquestrador único; mudanças ad hoc em produção sem revisão; residência de dados em SaaS.
- Mitigação: templates de workflow com guardrails e credenciais de menor privilégio; arquitetura híbrida; política de exportação/versionamento. IA: só como oportunidade (orquestração de ML), sem risco avaliado.
- QA: Q1 S, Q2 P, Q3 P, Q4 P, Q5 P, Q6 P, Q7 NA
## IEEE-090 Power Platform + IA Responsável (ASIANCON 2025)
- Tipo: revisão narrativa da literatura com seção "casos reais" sem método descrito. Cita "+20 estudos de caso", "entrevistas empíricas com administradores de TI", "test runs" e figuras (65% menos digitação manual, 30–50% mais visibilidade de processo) SEM método, amostra ou fonte. Nível 4. ALERTA: sem seção de método nem ameaças à validade; CI4 (traz evidência) duvidoso; levar à sessão de consenso.
- Plataforma: Microsoft Power Platform (Power Apps, Automate, BI, Virtual Agents). Perfil: citizen developers (central).
- Riscos: shadow IT/"dark IT", vazamento de dados, conectores mal configurados, acesso não autorizado em integrações (SAP, Salesforce, CRM), risco de insiders, políticas DLP e de ambiente aplicadas de forma desigual, falta de gestão do ciclo de vida de apps (dívida técnica quando o autor sai), controles de acesso fracos.
- IA (RQ5): viés, opacidade, privacidade, falta de responsabilização em fluxos de IA criados por não técnicos; sem suporte nativo a Responsible AI.
- Mitigação: DLP e governança de ambiente, controle de acesso, auditoria automatizada, rastreabilidade de propriedade e aposentadoria de apps, Center of Excellence (CoE), padrões de Responsible AI, XAI, humano no laço, treinamento.
- QA: Q1 S, Q2 P, Q3 N, Q4 N, Q5 P, Q6 N, Q7 N (propõe padrões "testados" sem método → N)
## IEEE-109 FSMicroGenerator (IEEE Access, jul/2025)
- Tipo: proposta com avaliação (ferramenta de geração de código low-code a partir de UML + templates; estudo comparativo em caso de gestão de estoque: 8 h, equipe de 2 júnior com a ferramenta vs 5 devs com 2–3 anos manual; métricas ISO 25010; JMeter; 2 avaliadores com rubrica Likert; normalização por escopo; código público). Nível 3. Ameaças à validade declaradas (assimetria de equipes, normalização).
- Plataforma: FSMicroGenerator (MEAN stack, microsserviços). Perfil: desenvolvedores profissionais juniores; citizen developer só citado (não central).
- Segurança incorporada: API Gateway com JWT, RBAC, criptografia de dados sensíveis, dupla validação (injeção, XSS, CSRF), rate limiting; pipeline DevSecOps com SAST, varredura de dependências, detecção de segredos, varredura de imagem de contêiner, Checkov (IaC), alertas Slack; monitoramento Prometheus.
- Eficácia de segurança: não medida diretamente; cobertura de requisitos não funcionais 100% (ferramenta) vs 33% (manual em 8 h) — proxy. Sem teste de vulnerabilidades.
- IA: GenAI citada como contraste (templates determinísticos mitigam riscos de dados de treino); IA não é parte da proposta.
- QA: Q1 S, Q2 P, Q3 S, Q4 P, Q5 P, Q6 S, Q7 S
## IEEE-178 Practitioners' Perceptions on Adoption of LCDPs (IEEE Access, mar/2023)
- Tipo: entrevistas semiestruturadas + Delphi de ranking com 17 especialistas (3 rodadas, jun–set 2022; participação caiu de 14 para 8; Kendall's W; best/worst scaling; entrevistas de acompanhamento). Nível 4 (opinião de especialistas com consenso formal; método robusto). Ameaças à validade declaradas (viés pró-LCDP, queda de participação).
- Plataforma: LCDPs em geral (efeito da plataforma adotada no ranking, Microsoft citada). Perfil: devs profissionais e citizen developers; participantes: consultores, gerentes de linha, vendas.
- Segurança é limítrofe (1 de 12 drivers/19 inibidores): "medo de riscos de segurança, conformidade e privacidade" ficou na metade superior do ranking dos inibidores em todas as rodadas; "falta de governança" também; "desenvolvimento complexo demais para citizen developers" idem. Driver: "redução de shadow IT". Fatores de pessoas e estrutura pesam mais que tecnologia.
- Mitigação/IA: não aplicável.
- QA: Q1 S, Q2 S, Q3 S, Q4 S, Q5 S, Q6 S, Q7 NA
## IEEE-183 Mineração de dados em redes elétricas com credibilidade low-code (ICNC-FSKD 2023, State Grid China)
- Tipo: proposta técnica de plataforma low-code "segura e confiável" (busca criptográfica verificável, agregação robusta em TEE, publicação de dados cifrados, interseção privada de conjuntos, reuso de módulos). Avaliação: ambiente de 6 servidores Linux e Tabela 2 comparando com técnicas existentes (ex.: recuperação 4x mais rápida; precisão +50% com clientes maliciosos; sobrecarga de comunicação −10%; eficiência de desenvolvimento +30–40%) sem descrever conjuntos de dados, baselines nem repetições. 4 páginas. Nível 3 (fraco).
- Plataforma: plataforma low-code própria da State Grid. Perfil: pessoal de negócio (marketing, infraestrutura, atendimento) usando ferramentas arrastar-e-soltar; citizen developer não é central.
- Riscos citados: riscos de segurança de dados e vazamento de privacidade em computação colaborativa (afirmados, sem evidência).
- Mitigação: criptografia pesquisável, TEE, PSI, homomorfismo (SM4), publicação com preservação de formato.
- IA: aprendizado federado (não é IA generativa).
- QA: Q1 P, Q2 P, Q3 N, Q4 N, Q5 P, Q6 N, Q7 P
## IEEE-194 Desensibilização dinâmica de dados sensíveis com tecnologia de linguagem de modelagem low-code (ICKECS 2022, Guangxi Power Grid)
- Tipo: proposta de sistema com avaliação (proxy/reescrita de SQL e processamento do result set, esquema KAD3 de k-anonimato, linguagem de modelagem low-code com gerador de código; teste de tempo de processamento por tipo de atributo e verificação de 3-anonimato). 5 páginas. Nível 3 (fraco).
- Plataforma: sistema próprio low-code de desensibilização. Perfil: gerentes e funcionários podem participar da iteração após treinamento; citizen developer não é central.
- Riscos: vazamento de dados sensíveis de bancos relacionais (por citação); reversibilidade/engenharia reversa da dessensibilização.
- Mitigação: dessensibilização dinâmica com controle de acesso refinado, k-anonimato (KAD3).
- QA: Q1 S, Q2 P, Q3 P, Q4 P, Q5 P, Q6 N, Q7 P
## IEEE-186 Qualidade de plataformas low-code e MDE para IoT (QRS 2022)
- Tipo: proposta com avaliação (modelo de qualidade estendido da ISO/IEC 25010; aplicado a 17 plataformas IoT extraídas de estudos anteriores: 11 MDE e 6 LCDP; análise de documentação/artigos, não de aplicações). Nível 3. Limitações declaradas (dados vêm dos artigos, não dos fornecedores).
- Plataformas: 11 MDE + 6 LCDP para IoT (ex.: AtmosphereIoT, IoTML). Perfil: desenvolvedores de IoT; citizen developer não é central.
- Segurança (limítrofe): característica "Segurança" da ISO 25010 é a menos atendida: suporte médio 5,5% nas MDE e 36,7% nas LCDP (confidencialidade 9,1%/33,3%; integridade 9,1%/50%; não repúdio 0%/16,7%; responsabilização 0%/33,3%). Só uma LCDP (AtmosphereIoT) cobre todas as subcaracterísticas de segurança; nas MDE só IoTML promove autenticação, confidencialidade e integridade. Fator: MDE implantadas localmente/offline dão menos atenção à segurança; LCDP em nuvem são mais expostas a ataques.
- QA: Q1 S, Q2 S, Q3 S, Q4 S (dados e tabela), Q5 S, Q6 S, Q7 P (modelo validado só com aplicação a 17 plataformas pelos autores)
## SB1-002 Lourenço, Gasiba, Pinto-Albuquerque. "You Are Doing it Wrong: On Vulnerabilities in Low Code Development Platforms" (CYBER 2023, IARIA, pp. 12–18; repositório ISCTE-IUL)
- Tipo: revisão leve da literatura (5 bases, 2019–2023, 10 artigos) + busca no CVE Details (21 plataformas, só CVEs com CWE; nº total e janela não informados) + 6 entrevistas com especialistas de segurança (mai/2023; 3 especialistas validaram). Nível 3 (dados de CVE + opinião; hierarquia do protocolo não cobre análise observacional). Prêmio de melhor artigo.
- Plataformas: Mendix, OutSystems, Salesforce, ServiceNow, Appian, Pega, Oracle APEX etc. (21, agregadas). Perfil: "desenvolvedor típico de LCDP é inexperiente"; citizen developers como público-alvo.
- Vulnerabilidades (top 3 por perspectiva): plataforma XSS (CWE-79), SQLi (CWE-89), CSRF (CWE-352); desenvolvedor: controle de acesso e funções administrativas (CWE-284), lógica de negócio (CWE-840), injeções (mapeamento CWE-250 não verificado); plugins: plugins/interfaces customizados, vazamento de dados (CWE-200), acesso não autorizado (CWE-285).
- Fatores: plataforma exige monitoramento, hardening, patching; desenvolvedor inexperiente, má configuração e lógica de negócio; plugins com poucos recursos de segurança e sem documentação.
- Mitigação: diretrizes gerais (avaliar plugins, cuidado com produtos descontinuados, verificar malware), sem avaliação; especialistas concordaram. IA: só na tabela da literatura.
- Limitações declaradas: revisão pode ter perdido artigos; CVE Details única fonte; 6 entrevistas; plataformas agregadas; campo imaturo.
- QA: Q1 P, Q2 P, Q3 P, Q4 S, Q5 S, Q6 S, Q7 NA
