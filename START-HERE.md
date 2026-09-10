# Start here

## Open the folder

Open this folder in Codex or Claude Code. Open it as an Obsidian vault too if you want visual browsing and backlinks.

## Add one source

Put one file in `inbox/`. Start with a small source you are allowed to process. Supported formats are listed in `automation/MULTIFORMAT-INGEST.md`.

## Use one sentence

Say:

> 把這份資料收進知識庫。

The agent preserves the original, creates a traceable raw record, checks existing knowledge, updates or creates wiki pages, adds meaningful two-way relationships, updates the index, and validates the result. It replies with one sentence when the complete flow passes.

## Ask a question

Say:

> Answer this question from the vault. Cite the wiki page and raw source. If evidence is missing, say what is missing: [your question]

## First-run limitation

Python 3.11 or newer must be installed. The first multi-format ingest may download pinned parser packages into `.vault-runtime/`. Scanned PDFs, images, audio, video, and legacy Office files need a separate OCR, transcription, or conversion step and will stop with an error.

