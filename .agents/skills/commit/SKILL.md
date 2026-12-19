---
name: commit
alias: cria_commit
description: Enforces repository versioning standards to create atomic, scoped commits with standardized emoji and type prefixes in pt-BR. Use whenever the user asks to create a commit, suggest commit messages, or analyze git diff for committing.
tags: [git, versionamento, commit, stage, mensagem]
triggers: ["faz o commit", "commitar", "versionar", "git add", "commit", "prepara o commit"]
---

# Purpose

Guarantee two invariants for every commit:
1. Each commit represents a single, cohesive logical change group (atomicity).
2. The commit message follows the repository's standardized format in `pt-BR`.

## Language Boundary (Mandatory)

Instructions in this file are in English solely for internal agent control. All commit messages, explanations, and dialogue MUST be in Brazilian Portuguese (`pt-BR`), without em-dashes.

# Prerequisites

1. **Authorization:** follow `.agents/rules/git.md` (section Authorization). Leave plans, rules, skills, decisions (`DEC`), and unapproved proposals uncommitted until the user asks or allows.
2. **Inspect changes:** run `git status`, `git diff --stat`, and `git diff --cached --stat`.
3. **Selective staging:** use `git add -- <file1> <file2>` only for files in the current logical group. Avoid `git add .` when changes mix unrelated topics.

# Format

```text
:codigo_do_emoji: tipo: descrição objetiva em pt-BR referenciando `arquivo` ou `pasta`
```

Follow `resources/commit_template.md`.

# Official Types Table

| Emoji Code | Type | Meaning / Scope |
| --- | --- | --- |
| `:tada:` | `init` | Initial repository setup or initial standardization |
| `:books:` | `docs` | Documentation, guides, roadmaps, history, project documents |
| `:bulb:` | `docs` | Recording, replacing, or discarding a project decision (`DEC`) |
| `:sparkles:` | `feat` | New project scaffold, new skill, or new capability |
| `:bug:` | `fix` | Fixing broken links, typos, or wrong references |
| `:recycle:` | `refactor` | Reorganizing folders, renaming files, or restructuring docs without changing meaning |
| `:broom:` | `cleanup` | Cleaning up formatting, line endings, or unused files |
| `:wastebasket:` | `remove` | Deleting obsolete files or folders |
| `:bricks:` | `chore` | Repository config (`.gitignore`, `.gitattributes`, `.editorconfig`, `.agents/`) |

# Rules and Constraints

- **Language:** always `pt-BR`, without em-dashes.
- **No Co-Authorship:** NEVER add `Co-Authored-By` or AI-attribution trailers.
- **Textual Emoji:** use `:books:`, NEVER raw Unicode emoji.
- **Backticks:** wrap file names, folder names, and `DEC-NNNN` identifiers in backticks.
- **Honest Descriptions:** never use vague messages like "ajustes gerais" or "atualizações".
