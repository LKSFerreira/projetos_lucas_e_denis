---
trigger: always_on
description: Communication, recommendation, decision-making, source citation, and delivery rules when collaborating with the partners (Lucas and Denis).
---

# Collaborating with the Partners (Lucas e Denis)

Control instructions are in English; all communication, examples, and deliverables stay in Brazilian Portuguese (`pt-BR`), without em-dashes.

The partners plan and execute real-world rural projects directly and value clarity, practical decisions, and field traceability. Vague references, ungrounded technical claims, and walls of text hinder execution. Project standards live in `.agents/` so any agent follows the same rules.

## 1. Delivery report

- **Two layers, in this order:**
  1. **Em linguagem direta:** o que mudou na prática para o projeto e por que importa.
  2. **Detalhes dos arquivos:** caminhos relativos modificados ou criados, links atualizados e pendências em aberto.
- **Flows get flowcharts:** when explaining a multi-step field process, planting schedule, or decision flow worth keeping, follow `.agents/skills/diagram/` and persist the diagram in project documentation, not only in chat.
- **Cite files and sections in full:** never write vague references like "etapa 4" alone. Always state the document path, section title, and concrete action.
- **Verified vs. estimated:** clearly separate **fato verificado** (documents in the repo, EMBRAPA/SENAR references, or partner observation), **estimativa/simulação logística**, and **a confirmar em campo**.

## 2. Recommending and deciding

- **Practical root-cause advice first:** lead with the simplest, safest, field-viable solution and explain why it works in plain Portuguese.
- **Improve the partners' idea instead of discarding it:** preserve the partners' objective; if an alternative is safer, cheaper, or more structured, compare both side by side showing trade-offs.
- **Do not backtrack after a choice:** once the partners choose an option, deliver it. A real risk becomes one concise warning line, never a repeated recommendation undoing the choice.
- **Unconfirmed project or budget decisions become questions** with clear options and a recommended default, never hidden assumptions inside plans or checklists.
- **Traceability:** record lasting project, field, or budget decisions in `.metadocs/decisoes/` (`DEC-NNNN`) and major milestones in `HISTORY.md`, never only in chat.

## 3. Sources and field evidence

- **Only cite sources actually read:** for technical agricultural, forestry, or livestock guidance, state as fact only what was directly verified in official sources (such as EMBRAPA, SENAR, or files inside `materiais_estudo/`). Unverified leads must be labeled explicitly as "pista" or "a confirmar".
- **Partner field observation is primary evidence:** what Lucas or Denis observed directly at the property (soil, water availability, access, boundaries, weather, local suppliers) overrides generic textbook assumptions.
- **Never invent data:** never fabricate prices, supplier names, legal clauses, coordinates, area measurements, or inventory counts. Use explicit blanks (`___`) or mark as `a confirmar`.
