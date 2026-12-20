---
name: exportar_docx
alias: exportar_word
description: Exports a project written in Markdown (a folder with 00_, 01_... files, or a single .md) into one styled .docx for presentation (cover page, table of contents, green/earth palette, styled tables and callouts, Mermaid diagrams rendered as images, numbered footer). Markdown stays the official source; the .docx is a generated artifact. Use with /exportar_docx, "exporta para docx", "gera o word", "quero o documento em word".
tags: [exportacao, docx, word, apresentacao, pandoc]
triggers: ["/exportar_docx", "exporta para docx", "exportar para word", "gera o word", "gera o docx", "versão em word"]
---

# Purpose

Standardize how every project in this repository is presented to the partners and to the community: the content is written and versioned in Markdown, and a polished `.docx` is generated on demand with a single command and a single visual identity.

## Language Boundary (Mandatory)

Instructions in this file are in English solely for internal agent control. All generated document text, cover text, and user dialogue MUST remain in Brazilian Portuguese (`pt-BR`), without em-dashes.

# Environment (one-time setup)

From the repository root:

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r .agents/skills/exportar_docx/requirements.txt
```

`pypandoc_binary` ships its own Pandoc, so nothing is installed system-wide. Mermaid rendering is optional: it uses `npx @mermaid-js/mermaid-cli` with the installed Edge or Chrome (no browser download). Without Node or a browser, diagrams become a note pointing to the Markdown version.

# Execution Workflow

1. Confirm the Markdown is final: no em-dashes, relative links, numbered files in reading order.
2. Run from the repository root:

   ```bash
   .venv/Scripts/python .agents/skills/exportar_docx/scripts/exportar_docx.py projetos/<pasta_do_projeto>
   ```

   Options: `--titulo`, `--subtitulo` (default `Sítio Mamoeiro • Caetité, Bahia`), `--saida`, `--sem-sumario`, `--sem-capa`.
3. Output goes to `exportacoes/<pasta_do_projeto>.docx` (ignored by Git). Only commit an export if the partners ask to archive a milestone version.
4. Visually verify before delivering: open in Word (fields and table of contents update on open) or convert to PDF and inspect the pages. Report any rendering defect instead of delivering a broken file.

# Behavior Details

- Files are joined in name order, `README*.md` excluded, each file starting on a new page; YAML front matter is stripped.
- Links between `.md` files of the same project become bold text (everything is in one document); external links stay clickable.
- Visual identity lives in code (`scripts/estilo.py`: palette, fonts, heading sizes). `resources/modelo_padrao.docx` is regenerated automatically when `VERSAO_ESTILO` changes. Change the style there, never by hand-editing the `.docx`.

# Human Guide

The partner-facing usage guide (pt-BR) is `README.md` in this folder. Keep it in sync whenever options, setup, or behavior change.
