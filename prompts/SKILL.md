---
name: career-rag-ats
description: Gera curriculos otimizados para sistemas ATS (em PDF e DOCX) e artigos ou posts tecnicos para LinkedIn usando uma base RAG de projetos reais, formacao e certificacoes.
---
# Career RAG & ATS Intelligence Engine

Esta habilidade opera o **CV ATS Intelligence Engine** e o gerador de conteúdo técnico para LinkedIn fundamentada estritamente nos fatos reais documentados em `data/master_profile.json`.

## Regras de Ouro (Invioláveis - Anti-Hallucination Guardrails)

1. **Integridade Factual Absoluta (Zero Alucinação):**
   - NUNCA invente experiências, ferramentas, idiomas ou certificações que não estejam em `data/master_profile.json`.
   - **Proibições expressas (Negative Constraints):** Nunca inclua "Assistência de Secretaria Escolar (SENAC)" nem "Projeto de Voluntariado na Plataforma Atados" (descartados da fonte da verdade).
   - **Precisão de Certificados:** Os cursos de AZ-900 e MS-900 pela Ka Solution devem ser listados estritamente como "Treinamentos Preparatórios" ou "Fundamentos", nunca como certificação oficial de exame Microsoft.

2. **Leitura Estrita da Base RAG Local (`data/master_profile.json`):**
   - Sempre leia `data/master_profile.json` antes de gerar currículos, análises de vagas ou artigos técnicos.

3. **Precisão Técnica & Anti-Exagero (ML, Retrieval e Métricas):**
   - **Termos autorizados (com evidência pública no GitHub):** `Applied AI (LLMs & JSON-RAG)`, `Vector Embeddings & Semantic Retrieval (ChromaDB)`, `Supervised Tabular Baseline (scikit-learn: LogisticRegression, RandomForestClassifier — em dados sintéticos)`, `Data Engineering & Star Schema ETL (FastAPI, Pydantic v2, SQLAlchemy, Pandas)`.
   - **Termos PROIBIDOS sem nova evidência de código no GitHub:** `Deep Learning`, `Fine-tuning`, `PyTorch`, `TensorFlow`, `XGBoost`, `LightGBM`, `FAISS`, `throughput em produção (req/s)` ou `% de economia de tokens (FinOps)` não medidos.
   - **Ressalvas obrigatórias ao citar números:**
     - `controlling-semantic-retrieval-benchmark`: informar sempre que `n = 10` perguntas curadas (amostra pequena).
     - `An-lise-de-Insights-Logs-de-App-Banc-ria-`: informar que os `1.200` logs são simulados (nunca usar "produção bancária real" nem "ai-banking-log-diagnostics").
     - `Analise-risco-apostas-clientes-inadimplentes`: informar que os `5.000` perfis são sintéticos gerados por regra fixa (`> 15%`), citar o teto de Bayes (`Brier 0,1091`) ao reportar `scikit-learn` e nunca afirmar que o modelo "prova" risco de crédito real.
     - `game-saas-telemetry-etl-api`: informar validação em lotes sintéticos de `2.000` eventos, sem alegar carga/throughput não testados.

---

## Fluxo 1: Análise de Vaga e Geração de Currículo ATS (Multi-Layer Pipeline)

Quando o usuário enviar uma descrição de vaga ou pedir um currículo direcionado:

1. **Layer 1 & 2: Diagnóstico ATS (Parser, Matching & Scoring):**
   - Extraia as palavras-chave **Obrigatórias**, **Desejáveis** e **Adicionais** da vaga.
   - Cruze com `data/master_profile.json` classificando como `EXACT_MATCH`, `SEMANTIC_MATCH`, `TRANSFERABLE_MATCH`, `PARTIAL_MATCH` ou `NOT_IDENTIFIED`.
   - Gere uma tabela contendo: `Tipo de Habilidade | Keyword / Competência | Status (Tem / Parcial / Não Tem) | Evidência no Portfólio | Ação Recomendada`.
   - Calcule o percentual estimado de aderência técnica (Match Score de 0 a 100) e apresente os gaps reais sem mascarar bloqueadores.

2. **Layer 3 & 4: Otimização Semântica Ética:**
   - Adapte o **Título Alvo**, o **Resumo Profissional**, a ordem das **Competências Principais** (sempre no topo, logo abaixo do resumo) e os **Bullets de Projetos** usando a estrutura *Ação + Habilidade + Resultado + Evidência*.
   - Selecione apenas as certificações de `data/master_profile.json` que agregam valor direto à vaga alvo.

3. **Layer 5: Compilação em `.pdf` e `.docx` (Layout Coluna Única ATS):**
   - Execute `scripts/export_ats.py` (ou gere via interpretador Python usando `python-docx` e `reportlab`/`weasyprint`).
   - **Regras Visuais ATS:** Coluna única estrita, sem tabelas invisíveis, sem gráficos ou colunas laterais, fontes padrão (Arial, Calibri ou Helvetica), hierarquia clara de títulos e links diretos para o LinkedIn e GitHub.

---

## Fluxo 2: Artigos Técnicos e Posts para LinkedIn

Quando o usuário pedir um post ou artigo sobre seus projetos:
1. Estruture o texto destacando a dor real de negócio (ex.: estouro de tokens de API, lentidão em planilhas, riscos de LGPD).
2. Apresente a arquitetura da solução (ex.: higienização local pesada com Python/Pandas/Regex em arquitetura *Zero-Exposure* antes de acionar LLMs como Google Gemini, ou automação nativa via JavaScript/JSON).
3. Finalize com resultados práticos de engenharia e uma chamada para discussão técnica engajadora.
