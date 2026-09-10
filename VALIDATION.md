# Validation

## Stable-release checks

The `v2.0.0` release is considered stable when all checks pass on Windows and macOS:

1. Package and privacy checks pass.
2. TXT, multiline CSV, text PDF, DOCX, PPTX, and XLSX normalization passes.
3. Duplicate source detection passes.
4. A source outside the opened starter is rejected.
5. A PDF without extractable text and a legacy Office file fail clearly.
6. Wiki pages cite the normalized raw record.
7. New relationships resolve, include a relationship type, and are reciprocal.
8. Changed wiki pages are present in `index.md`.
9. The Windows launcher runs on Windows and the shell launcher passes syntax and execution tests on macOS.
10. A clean extracted package contains no personal source, absolute personal path, credential, or generated runtime.

These checks establish package integrity and workflow behavior. They do not prove that every model will make the same semantic relationship judgment. The operating rules require candidate review and forbid links based only on shared words.

## External usability

A non-owner usability run remains a separate evidence level. A qualifying tester must use a clean tagged package, follow only `START-HERE.md`, ingest one supported source with the one-sentence command, receive the minimal success response, and retrieve a cited answer. Submit the result with the clean-room usability issue template. State the operating system, AI client, release tag, source format, success or failure, and any unclear instruction without including private source content.

Status for `v2.0.0`: automated release checks passed on Windows and macOS; awaiting the first non-owner usability record.
