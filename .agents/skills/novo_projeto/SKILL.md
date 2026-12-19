---
name: novo-projeto
alias: cria_projeto_rural
description: Ideates, plans, and scaffolds a new real-world rural/agricultural/livestock project inside `projetos/` following the repository's standardized structure (inspired by `piloto_plantio_escalonado_em_talhoes`). Use when creating a new pilot project, planning a new farm initiative, or structuring an idea into actionable documents.
tags: [projeto, piloto, planejamento, campo, estrutura, template]
triggers: ["/novo-projeto", "novo projeto", "criar piloto", "estruturar projeto", "planejar projeto", "idealizar projeto"]
---

# Purpose

Help Lucas and Denis turn an idea into a clear, actionable, field-ready project inside `projetos/<nome_do_projeto>/`, following the repository's naming, documentation, and evidence standards.

## Language Boundary (Mandatory)

Instructions in this file are in English solely for internal agent control. All dialogue, generated project files, tables, and checklists MUST remain in Brazilian Portuguese (`pt-BR`), without em-dashes.

# Execution Workflow

## 1. Discovery and alignment
Before creating files, gather or confirm with the partners (only what is missing):
- **Nome e objetivo do projeto:** o que será executado e qual resultado prático se espera.
- **Propriedade / área:** onde será feito (ex.: Sítio Manga Velha, Sítio Mamoeiro, ou área a definir).
- **Escala inicial:** é um piloto pequeno ou implantação definitiva?
- **Restrições conhecidas:** orçamento-alvo, janela climática/chuvas, água, mão de obra, materiais já existentes.

Check `materiais_estudo/`, `mapeamento_georreferenciamento/`, and `.metadocs/decisoes/` for relevant technical references or existing decisions before proposing numbers or practices.

## 2. Choose the right level of structure
Do not over-engineer small ideas. Pick one of two formats:

- **Projeto enxuto (1 arquivo):** para estudos iniciais ou frentes simples.
  - `projetos/<nome_do_projeto>.md` (usando `.agents/templates/projeto_visao_geral.md`).
- **Projeto estruturado / piloto de campo (pasta numerada):** para projetos com compras, execução em campo, custos e controle recorrente (mesmo padrão de `projetos/piloto_plantio_escalonado_em_talhoes/`):
  - `projetos/<nome_do_projeto>/00-<nome_do_projeto>.md` (visão geral, objetivo, escopo, mapa de leitura e critérios de sucesso)
  - `projetos/<nome_do_projeto>/01_compras_e_fornecedores.md` (insumos, orçamentos, critérios de compra e recebimento)
  - `projetos/<nome_do_projeto>/02_campo_e_manejo.md` (preparo, implantação, manejo, cronograma e cuidados)
  - `projetos/<nome_do_projeto>/03_registros_e_decisoes.md` (estrutura de pastas por campanha, controle de custos, fotos e relatório mensal)
  - `projetos/<nome_do_projeto>/04_inventario_e_controle.md` (planilha/ficha de censo ou acompanhamento periódico, quando aplicável)

Adapt the module titles to the actual project (e.g., a corral or pasture project might replace "inventário" with "medição e materiais").

## 3. Write grounded, honest documents
- Clearly label every number as **verificado**, **estimativa/simulação**, or **a confirmar em campo**.
- Use relative links between all files inside the project folder.
- Follow `snake_case`, lowercase, no accents, no spaces for all folder and file names.
- Never invent supplier names, quotes, or technical prescriptions not backed by verified sources.

## 4. Update repository indexes
- Add the new project to `ROADMAP.md` (with context, objective completion criteria, and initial checklist).
- Update the directory tree in `README.md` when a new project folder is created.

# Rules and Constraints

- Leave all new project files uncommitted for the partners to review (`.agents/rules/git.md`).
- Present a concise 2-layer summary: practical overview of what was structured + list of created files and open questions to confirm in the field.
