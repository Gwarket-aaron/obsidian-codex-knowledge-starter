# Obsidian × Codex Knowledge Starter

[![Package validation](https://github.com/Gwarket-aaron/obsidian-codex-knowledge-starter/actions/workflows/package-validation.yml/badge.svg)](https://github.com/Gwarket-aaron/obsidian-codex-knowledge-starter/actions/workflows/package-validation.yml)
[![Release](https://img.shields.io/github/v/release/Gwarket-aaron/obsidian-codex-knowledge-starter)](https://github.com/Gwarket-aaron/obsidian-codex-knowledge-starter/releases/latest)

A clean starter folder for building your own local, searchable knowledge base with Obsidian and Codex.

It separates:

- `raw/`: source records preserved before interpretation
- `wiki/`: reviewed, reusable knowledge
- `index.md`: navigation and current scope
- `log.md`: visible maintenance history
- `AGENTS.md`: operating rules for Codex

This repository contains no private vault content. The example is synthetic.

## Evaluate it quickly

| Time | What to inspect | What it shows |
| --- | --- | --- |
| 30 seconds | [`START-HERE.md`](START-HERE.md) | The first safe workflow and the human-approval boundary |
| 2 minutes | [`examples/synthetic-first-ingest/`](examples/synthetic-first-ingest/) | A synthetic source, proposed synthesis, and cited query as one traceable loop |
| 5 minutes | [`VALIDATION.md`](VALIDATION.md) and the passing badge above | Package checks, clean-room evidence, and the limits of current validation |

To try it yourself, download the [latest release](https://github.com/Gwarket-aaron/obsidian-codex-knowledge-starter/releases/latest) and follow **First successful task** below.

## What you need

- [Obsidian](https://obsidian.md/download) or another Markdown reader
- Codex with access to the folder you intentionally open
- one Markdown or plain-text source you are allowed to process

No Obsidian community plugin is required for the first workflow.

## First successful task

1. Download and extract the latest release.
2. Open the extracted folder as an Obsidian vault.
3. Open the same folder as the Codex workspace.
4. Put one source file in `raw/`.
5. Ask Codex:

   > Preserve this source, propose one reusable wiki page, and show me the proposed changes before updating the wiki.

6. Review the proposal.
7. Confirm or revise it.
8. Ask a question and require the answer to cite both the wiki page and raw source.

The expected loop is:

`raw source → proposed synthesis → human confirmation → wiki update → cited query`

## Important boundary

Codex may only work inside the folder you intentionally opened. Reusable wiki judgments require confirmation. Missing evidence must remain missing.

This starter does not:

- scan the rest of your computer
- include Aaron Huang's private knowledge
- provide cloud sync or backups
- claim enterprise or multi-user governance
- turn unverified web material into internal fact

## Folder map

```text
.
├── AGENTS.md
├── START-HERE.md
├── index.md
├── log.md
├── raw/
├── wiki/
│   ├── concepts/
│   ├── entities/
│   ├── notes/
│   └── references/
├── templates/
└── examples/
```

## Version

Current package: `v1.0.0`

The clean-room structure is covered by automated package and privacy-boundary checks. Independent non-owner usability validation remains a separate evidence state; see [`VALIDATION.md`](VALIDATION.md) and [`tests/clean-room-dry-run.md`](tests/clean-room-dry-run.md).

The repository is licensed under the [MIT License](LICENSE).
