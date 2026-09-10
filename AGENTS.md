# Knowledge Starter rules for Codex

These rules apply to this folder. Obsidian is an optional reading interface. Markdown files are the knowledge system.

## Natural-language commands

- `把這份資料收進知識庫`, `add this to the knowledge base`, or an equivalent request with one clear attachment or path authorizes the complete ingest flow. Do not ask for a second confirmation.
- `query: <question>` or `ask the vault: <question>` starts a read-only answer from this folder.
- If more than one source could match, ask which source the user means.

## Ingest

1. Work only inside this folder. Use an outside source only when the user explicitly names or attaches it, then copy it into `inbox/` before processing.
2. Preserve the original in `inbox/`. Never rewrite or delete it.
3. Read `automation/MULTIFORMAT-INGEST.md` and normalize the source into immutable Markdown under `raw/`.
4. Read `index.md`, then inspect the most relevant existing wiki pages.
5. Update an existing page when the source adds evidence or changes a view. Create a page only when no existing page owns that reusable knowledge.
6. Every reusable claim must cite the normalized raw record. Add bidirectional `related` links only for meaningful relationships. State the type in the page body: extension, example, source, method, contrast, conflict, evolution, same project, or pending review.
7. Shared keywords are not enough. When no meaningful relationship exists, use `relation_review: no-match` instead of forcing a link.
8. Update `index.md` and append a concise entry to `log.md`.
9. Run `automation/validate-vault-links.py --raw <raw-path> <changed-wiki-pages...>`. Ingest is incomplete until it passes.
10. On success, reply only `已收進知識庫。` Use the user's language when it is not Chinese. Give details only for ambiguity, failure, or required permission.

## Query

- Query is read-only.
- Start from `index.md`, follow one layer of `related` links, and verify claims through `sources` in `raw/`.
- Cite the wiki and raw paths. If evidence is missing, say what is missing. Do not silently search the web.

## Safety

- Never upload source material to an online OCR, transcription, or conversion service.
- Never expose credentials or private source content in issues, examples, or external messages.
- Never commit, push, publish, delete, bulk move, or rename files unless the user explicitly requests it.

