---
name: sync
alias: sincroniza_contexto
description: Resumes repository context autonomously from project files, roadmap, history, active field projects, decisions, and Git state without relying on pasted chat summaries. Use at the start of a new chat, with /sync, "onde paramos", "retoma o contexto", or "status do projeto".
tags: [contexto, sincronizacao, status, roadmap, projetos]
triggers: ["/sync", "novo chat", "sincroniza", "onde paramos", "retoma o contexto", "retomar", "status do projeto", "contexto"]
---

# Purpose

A new session's context comes from the **repository**, never from memory or pasted text from a previous chat. This skill reads the authoritative project documents and Git history, cross-checking them against reality.

## Language Boundary (Mandatory)

Instructions in this file are in English solely for internal agent control. All status reports, summaries, and user dialogue MUST remain strictly in Brazilian Portuguese (`pt-BR`), without em-dashes.

# Execution Workflow

## 1. Rules
Read `AGENTS.md` and `.agents/rules/` (`language.md`, `trabalho_com_os_socios.md`, `documentacao.md`, `git.md`).

## 2. Repository roadmap and history
Read:
- `README.md`
- `ROADMAP.md`
- `HISTORY.md`

## 3. Active projects and decisions
- List and inspect active folders/documents in `projetos/`.
- Read `.metadocs/decisoes/README.md` to see which project decisions (`DEC`) are currently in force.

## 4. Git state
Run:
```bash
git log -n 15 --oneline
git status --short
git branch --show-current
```
Highlight any uncommitted files or commits that are not yet reflected in `ROADMAP.md` or `HISTORY.md` as **divergências**.

## 5. Summary report (in pt-BR)
Present a concise summary:
- **Onde paramos:** estado confirmado pelos arquivos e últimos commits.
- **Projetos ativos:** lista do que está em andamento em `projetos/` e próximos passos objetivos.
- **Decisões vigentes:** resumo curto do que consta em `.metadocs/decisoes/README.md` (ou "Nenhuma registrada ainda").
- **Divergências ou pendências:** arquivos não commitados, itens em aberto ou bloqueios que dependem dos sócios.

# Rules and Constraints

- **Read-Only by Default:** do not modify project files during synchronization unless explicitly requested.
- **No Hallucinated Progress:** report only what is proven by repository files and Git history.
