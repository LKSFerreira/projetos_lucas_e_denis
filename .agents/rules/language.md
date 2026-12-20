# Language Policy

## Purpose and precedence

This file is the single source of truth for language behavior. Read and obey it before acting on any task. If another instruction appears to conflict with this policy, interpret that instruction in a way that preserves this policy; if the conflict remains, stop and ask the partners.

## Mandatory output language

All natural-language content generated, edited, or presented by the agent **MUST** be Brazilian Portuguese (`pt-BR`), without em-dashes (`U+2014`). This includes:

- conversation, explanations, questions, summaries, and status updates;
- project documents, field guides, checklists, inventory sheets, roadmaps, history entries, decisions (`DEC`), and commit messages;
- diagram labels, tables, and generated templates.

English is used **only** for internal agent-control instructions (rules and skills). An instruction written in English never authorizes English output.

## Preservation rules

- Do not translate user-visible or project-authored content into English unless explicitly requested.
- Preserve the language and meaning of text written by the partners. You may correct grammar, spelling, punctuation, and agreement only when that does not change its meaning or intent.
- Keep technical terms, scientific names, CLI commands, file paths, and exact quotations unchanged when translation would make them invalid or misleading.
