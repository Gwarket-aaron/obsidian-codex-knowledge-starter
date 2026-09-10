# Security

## Report a problem

Open a GitHub issue without including private notes, credentials, personal paths, or source content. If a report requires sensitive evidence, do not publish that evidence in an issue.

## Safe operation

- Open only the folder you intend Codex to use.
- Keep source files in `inbox/` and preserve them unchanged.
- Never store API keys or passwords in Markdown notes.
- Back up the folder before bulk changes.
- Treat downloaded community plugins and sync services as separate trust decisions.
- Review the pinned Python dependencies before the first bootstrap if your environment requires a software approval process.

The v2 package includes local Python and shell automation. The normalizer reads only a source explicitly placed inside the starter. The first bootstrap can access the Python package registry to install pinned dependencies; source processing remains local.
