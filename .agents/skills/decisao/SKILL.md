---
name: decisao
alias: registra_decisao
description: Records a durable project decision (field, business, infrastructure, or documentation) as a short DEC file in `.metadocs/decisoes/`, updates the index in `.metadocs/decisoes/README.md`, and handles replacing or discarding past decisions cleanly without editing history. Use with /decisao, "registra essa decisão", "ficou decidido", "essa decisão mudou", "essa decisão caiu".
tags: [decisao, campo, negocio, infraestrutura, registro, metadocs]
triggers: ["/decisao", "registra essa decisão", "ficou decidido", "documenta a decisão", "por que escolhemos", "essa decisão mudou", "essa decisão caiu"]
---

# Purpose

Turn a decision that was **already made** by the partners (Lucas and Denis) into a short, durable record, so months later anyone understands **why** a choice was made (e.g., species, spacing, pasture division, corral model, supplier rules, budget limits). Rules: `.agents/rules/documentacao.md`.

## Language Boundary (Mandatory)

Instructions in this file are in English solely for internal agent control. All user dialogue, DEC files, and index entries MUST be in Brazilian Portuguese (`pt-BR`), without em-dashes, using paths relative to the repository root.

# When NOT to use

- Open debates still being discussed -> keep inside the project file until decided.
- Minor reversible adjustments -> put in the commit message or project notes.
- Completed milestones -> record in `HISTORY.md`.

# Execution Workflow

## A. New decision

1. Inspect `.metadocs/decisoes/` and `.metadocs/decisoes/encerradas/` to find the next free sequential number (`DEC-0001`, `DEC-0002`, etc.). Numbers are never reused.
2. Check if a currently valid decision covers practically the same subject. If so, follow workflow B (merge and replace) instead of creating a conflicting sibling.
3. Name the file `DEC-NNNN_assunto_curto.md` (lowercase `snake_case`, no accents, up to 7 words).
4. Copy `.agents/templates/decisao.md` and fill it strictly from what was decided (never invent alternatives, numbers, or field evidence; if no alternative was discussed, write "Nenhuma alternativa foi discutida").
5. Update the table in `.metadocs/decisoes/README.md` with the new valid decision.
6. If the decision originated in a project document under `projetos/`, add a short citation to `DEC-NNNN` there.

## B. Decision changed or merged

1. Create a new `DEC-MMMM` (workflow A) with `substitui: [DEC-NNNN]`. Repeat everything that remains valid so readers do not need to open the old file.
2. In the old file, change ONLY `status: substituida` and `substituido_por: DEC-MMMM`. Do not edit its body text.
3. Move the old file to `.metadocs/decisoes/encerradas/` (prefer `git mv` when tracked).
4. Update `.metadocs/decisoes/README.md` (remove from active table and list under encerradas).

## C. Decision dropped

1. Change ONLY `status: descartada` in the YAML header.
2. Append a `## Descarte` section at the end with date and reason.
3. Move the file to `.metadocs/decisoes/encerradas/`.
4. Update `.metadocs/decisoes/README.md`.

# Confirmation Gates

Ask the partners before:
- Marking an existing decision as `substituida` or `descartada` when not explicitly stated.
- Committing: DEC files stay uncommitted for review in the IDE unless the user asks to commit.
