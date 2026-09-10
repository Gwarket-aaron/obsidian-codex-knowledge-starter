# Obsidian × Codex Knowledge Starter

A local knowledge starter for Obsidian, Codex, and Claude Code. Add a source, ask the agent to save it, and the workflow preserves the original, creates traceable Markdown evidence, connects related knowledge, and keeps later answers linked to sources.

Obsidian is the reading and navigation interface. The knowledge remains ordinary local files.

## What it handles

- Markdown, text, JSON, YAML, and CSV
- PDF files with extractable text
- Word `.docx`
- PowerPoint `.pptx`
- Excel `.xlsx` and `.xlsm`
- source hashing and duplicate detection
- wiki updates, typed bidirectional relationships, and cited queries

Scanned PDFs, images, audio, video, and legacy Office formats are not supported in this version.

## What you need

- Windows 10/11 or a current macOS version
- Python 3.11 or newer
- Codex or Claude Code with access to the extracted folder
- Obsidian if you want a visual reading interface

No Obsidian community plugin is required. On first document ingest, the launcher may create `.vault-runtime/` and download the pinned local parser dependencies. Source files are not uploaded by these scripts.

## First use

1. Download and extract the package.
2. Open the folder in Codex or Claude Code. You may also open it as an Obsidian vault.
3. Put a source in `inbox/`, or attach one clearly in the conversation.
4. Say: `把這份資料收進知識庫。`
5. After the agent replies `已收進知識庫。`, ask a question about the source.

The full loop is:

`original source → immutable raw evidence → related wiki knowledge → validated links → cited answer`

## Folder map

```text
.
├── AGENTS.md
├── CLAUDE.md
├── START-HERE.md
├── inbox/
├── raw/
├── wiki/
├── index.md
├── log.md
├── templates/
├── automation/
└── tests/
```

## Safety boundary

The workflow only processes a source the user deliberately adds or identifies. It does not scan the rest of the computer, upload files to a conversion service, search the web to fill evidence gaps, or include another person's knowledge.

## Version

Package source: `v2.0.0` release candidate. The public `v1.0.0` release remains the latest published version until the v2 release gate and publication are complete.

The repository is licensed under the [MIT License](LICENSE).
