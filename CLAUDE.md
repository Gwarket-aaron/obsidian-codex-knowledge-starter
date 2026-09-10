# Knowledge Starter rules for Claude Code

These rules apply to this folder. Treat Obsidian as the optional reading interface and Markdown files as the knowledge system.

## Natural-language commands

- `把這份資料收進知識庫`, `add this to the knowledge base`, or an equivalent request with one clear attachment or path means: complete the full ingest flow without asking for a second confirmation.
- `query: <question>` or `ask the vault: <question>` means: answer only from this folder and cite both the reusable wiki page and the raw source.
- If more than one source could match, stop and ask which source the user means.

## Ingest

1. Work only inside this folder. A source outside it may be used only when the user explicitly names or attaches it; copy that source into `inbox/` before processing.
2. Preserve the original file in `inbox/`. Never rewrite or delete it.
3. Read `automation/MULTIFORMAT-INGEST.md`. Normalize the source into immutable Markdown under `raw/`.
4. Read `index.md`, then inspect the most relevant existing wiki pages. Do not scan unrelated parent folders.
5. Update an existing page when the source adds evidence or a changed view. Create a page only when no existing page owns the reusable knowledge.
6. Every reusable claim must cite the normalized raw record. Add a bidirectional `related` link only when the relationship is meaningful. State whether it is an extension, example, source, method, contrast, conflict, evolution, same project, or pending review.
7. Do not create a relationship only because two pages share keywords. When no meaningful relationship exists, set `relation_review: no-match` on the new page.
8. Update `index.md` and append a concise entry to `log.md`.
9. Run `automation/validate-vault-links.py` on every wiki page changed by this ingest. An ingest is incomplete until validation passes.
10. If everything passes, reply only: `已收進知識庫。` Use the user's language when it is not Chinese. Report details only when the source is ambiguous, processing fails, or additional permission is required.

## Query

- Query is read-only.
- Start from `index.md`, follow one layer of `related` links, and return to `sources` in `raw/` when verifying a claim.
- Cite file paths. If the folder does not contain the answer, say what evidence is missing. Do not silently search the web.

## Safety

- Never upload source material to an online OCR, transcription, or conversion service.
- Never expose credentials or private source content in issues, examples, or external messages.
- Never commit, push, publish, delete, bulk move, or rename files unless the user explicitly requests it.
