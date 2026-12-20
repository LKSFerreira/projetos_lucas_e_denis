---
trigger: always_on
description: Version-control and commit rules adapted for a rural project and documentation repository.
---

# Git Rules

## Authorization

- **Criterion: the impact if the user does not review the change.** The user reviews modified files in the IDE; a commit removes the change from that review view.
  - **May commit without asking:** only low-impact corrections explicitly approved in the conversation (such as fixing a typo or updating a broken link).
  - **Leave uncommitted:** new or edited project plans, field checklists, rules and skills (`.agents/`, `AGENTS.md`), decisions (`DEC`), scripts, and any proposal awaiting partner alignment. Suggest a checkpoint commit and commit only with permission.
  - **Unapproved proposals stay uncommitted.**
- Push and tag actions require an explicit user request.
- Never revert changes made by the user without clear approval.

## Commits

- Keep commits atomic: each commit represents one clear logical objective (e.g. organizing property files, updating a pilot project guide, recording a decision).
- **No co-authorship trailers:** commits MUST NEVER include `Co-Authored-By`, "Generated with ...", or any equivalent AI attribution line.
- Do not use `git add .`, `git add -A`, or `git commit -a` when pending changes belong to different topics. Stage specific files with `git add -- <file1> <file2>`.
- Commit messages MUST follow `.agents/skills/commit/` in Brazilian Portuguese (`pt-BR`), without em-dashes.

## Large binary files

- `.kmz` files are tracked by Git LFS (`*.kmz` rule in `.gitattributes`). Keep that rule for any new `.kmz` and confirm with `git check-attr filter -- <file>` before committing.
- Avoid unnecessary edits or re-saves of large binary files (such as `mapeamento_georreferenciamento/meus_lugares_web.kmz`, ~68 MB): every new version consumes LFS storage.
- If new high-resolution field photos accumulate per campaign, evaluate storing them outside Git or using Git LFS before committing large batches.

## Branching (optional for solo or pair documentation work)

- Small documentation updates may be committed directly on `main` when working synchronously.
- For major new project proposals or large reorganizations, prefer a short-lived branch (`docs/...` or `projeto/...`) to review cleanly before merging into `main`.
- If scripts or code are eventually added to this repository, validate them before integrating into `main`.
