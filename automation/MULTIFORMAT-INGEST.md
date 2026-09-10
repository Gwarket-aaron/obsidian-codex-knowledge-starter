# Multi-format ingest

This layer converts supported local files into immutable Markdown evidence before wiki synthesis.

## Supported inputs

- Text: `.md`, `.txt`, `.json`, `.yaml`, `.yml`
- Tables: `.csv`, `.xlsx`, `.xlsm`
- Documents: `.pdf`, `.docx`, `.pptx`

Legacy Office files (`.doc`, `.ppt`, `.xls`), scanned PDFs without a text layer, images, audio, and video are not supported. Stop with the exact limitation. Never upload private material to an online converter, OCR, or transcription service.

## First-run setup

The launcher uses an existing compatible Python runtime when available. Otherwise it creates `.vault-runtime/` and installs the versions pinned in `automation/requirements-vault-normalizer.txt`. This setup downloads Python packages but does not upload source files.

- Windows: `powershell -NoProfile -ExecutionPolicy Bypass -File automation/run-vault-normalizer.ps1 inbox/<file> -Slug <english-slug>`
- macOS or Linux: `bash automation/run-vault-normalizer.sh inbox/<file> <english-slug>`

Python 3.11 or newer is required. If Python is missing or dependency installation fails, stop and report that issue.

## Contract

1. Keep the original file unchanged in `inbox/`.
2. The normalizer calculates SHA-256 and checks `raw/` for duplicate content.
3. A successful run creates `raw/YYYY-MM-DD-slug.md` with the relative original path, format, hash, extraction method, extracted text, and extraction boundary.
4. `created` means continue with wiki synthesis. `duplicate` means reuse the returned raw record. `error` means stop.
5. Inspect the original file when layout, charts, images, formulas, comments, or speaker notes affect the conclusion.
6. After wiki changes, run the link validator described in `CLAUDE.md` or `AGENTS.md`.
