---
name: diagram
alias: diagrama_executivo
description: Creates executive-grade Mermaid flowcharts and process maps with the ELK layout engine (Dark Slate palette, 90-degree orthogonal geometry, left-aligned typography, semantic node IDs). Ideal for visualizing field operations, planting schedules, pasture rotation, purchase workflows, and project phases. Use with /diagram, "cria um diagrama", "gera um fluxograma", or "desenha o fluxo".
tags: [diagrama, mermaid, elk, fluxograma, processo, campo, visual]
triggers: ["/diagram", "cria um diagrama", "gera um fluxograma", "diagrama mermaid", "fluxo visual", "desenha o fluxo", "faz um diagrama", "desenhe o fluxo"]
---

# Purpose

Establish the visual standard for process flowcharts and operational maps in this repository: sober, readable, executive-ready Mermaid diagrams whose source remains semantic and auditable in plain Markdown.

## Language Boundary (Mandatory)

Instructions in this file are in English solely for internal agent control. All text inside diagrams (titles, node labels, edge labels), explanations, and user dialogue MUST remain strictly in Brazilian Portuguese (`pt-BR`), without em-dashes.

# Visual Standard

1. **Dark Slate palette:** node fill `#182232`, secondary/title fill `#0f172a`, text `#f8fafc` / `#e2e8f0`. Borders by role: master/title in silver (`#cbd5e1`), pillar 1 planning/domain in steel blue, pillar 2 field execution/operation in bronze, pillar 3 records/results in sage green. Exact values in `resources/paleta_cores.md`.
2. **Orthogonal geometry:** `layout: elk` with 90-degree connections and sharp arrows (`stroke-width: 2px`, `#94a3b8`).
3. **Left-aligned typography:** box content uses `text-align: left; white-space: nowrap;`, title separated from items by `<hr/>`, line breaks manual with `<br/>`.
4. **Semantic IDs:** use descriptive IDs (`planejamentoArea`, `orcamentoMudas`, `plantioCampo`, `censoPosicoes`), never `A`, `B`, `node1`.
5. **Anti-cut SVG rule:** copy the init block and `classDef` list verbatim from `resources/template_executivo_elk.md` and wrap compound edge labels with `&nbsp;`: `-->|&nbsp;Aprovado&nbsp;|`.

# Execution Workflow

1. Identify the real stages, decisions, and outputs from the project document (do not invent steps).
2. Start from `resources/template_executivo_elk.md` keeping the init block and `themeCSS` intact.
3. Keep each box concise (1 bold title + up to 4 short bullet items). Split flows larger than ~12 nodes into two linked diagrams.
4. Deliver inside a ```` ```mermaid ```` block in the target Markdown file (or in chat if no file was specified).
