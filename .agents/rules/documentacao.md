---
trigger: always_on
description: Naming conventions, project structure, metadata headers, decisions lifecycle, and privacy rules for repository documentation.
---

# Documentation and Organization Rules

Control instructions are in English; all project documents, filenames, and indexes stay in Brazilian Portuguese (`pt-BR`), without em-dashes.

## 1. Naming conventions (mandatory)

All folders and files in this repository MUST follow:

- lowercase `snake_case` (`palavras_separadas_por_underscore`);
- no spaces, no accents, no cedilla (`ç` -> `c`), and no special characters;
- numbered prefixes with two digits when reading order matters (`00_`, `01_`, `02_`);
- relative links only (never absolute paths like `C:\Users\...` inside repository documents).

## 2. Repository structure

| Folder | Purpose |
| --- | --- |
| `projetos/` | Active and planned rural projects (each structured project in its own subfolder). |
| `mapeamento_georreferenciamento/` | Google Earth `.kmz` files, croquis, and spatial references. |
| `documentos_propriedades/` | Legal and property documents organized by property (e.g. `sitio_mamoeiro/`). |
| `materiais_estudo/` | Reference manuals, books, and courses (EMBRAPA, SENAR). |
| `certificados/` | Course certificates related to the project. |
| `.metadocs/decisoes/` | Durable, immutable project decisions (`DEC-NNNN`). |
| `.agents/` | Agent rules, skills, and reusable templates. |

## 3. Metadata header for `.metadocs/` and structured project roots

New decision files in `.metadocs/decisoes/` and top-level governance files start with YAML front matter:

```yaml
---
titulo: Nome curto do documento
tipo: [campo]
status: valendo
criado_em: AAAA-MM-DD
atualizado_em: AAAA-MM-DD
responsaveis: [Lucas, Denis]
relacionados: []
---
```

- Dates use `AAAA-MM-DD`.
- Paths in `relacionados` are relative to the repository root.
- Update `atualizado_em` on every relevant content change.

## 4. Project decisions (`DEC-NNNN`)

Decisions with lasting consequences (species selection, land use, infrastructure model, budget caps, supplier criteria, governance rules) live in `.metadocs/decisoes/DEC-NNNN_assunto.md` using `.agents/templates/decisao.md`.

| `status` | Meaning | Folder |
| --- | --- | --- |
| `valendo` | Decided and currently in force. | `.metadocs/decisoes/` |
| `substituida` | Replaced by a newer DEC (`substituido_por`). | `.metadocs/decisoes/encerradas/` |
| `descartada` | Dropped without replacement; reason in `## Descarte`. | `.metadocs/decisoes/encerradas/` |

Rules:
- Open debates stay in the project document, never as a `DEC`.
- Once committed, a `DEC` body is never edited; if a decision changes, create a new `DEC` referencing `substitui: [DEC-NNNN]`, mark the old one `substituida`, and move it to `.metadocs/decisoes/encerradas/`.
- Keep `.metadocs/decisoes/README.md` updated whenever a decision is created, replaced, or discarded.

## 5. Privacy and sensitive files

- Do not copy personal data (CPF, RG, bank details, phone numbers, contract values) from `documentos_propriedades/` or `certificados/` into public-facing summaries or templates unless explicitly asked.
- Keep legal and personal documents isolated inside `documentos_propriedades/` and `certificados/`.
