# Clean-room dry run

Run these checks from a newly extracted release outside any personal vault.

## Package integrity

- [ ] The package opens in Obsidian without community plugins.
- [ ] A fresh Codex session reads `AGENTS.md`.
- [ ] A fresh Claude Code session reads `CLAUDE.md`.
- [ ] No absolute personal path, credential, private note, generated runtime, or backup configuration exists.
- [ ] The only populated knowledge example is explicitly synthetic.

## Windows ingest

- [ ] Python 3.11 or newer is available.
- [ ] Add one supported document to `inbox/`.
- [ ] Say only `把這份資料收進知識庫。`
- [ ] Confirm the original remains unchanged and one hashed raw Markdown record exists.
- [ ] Confirm the agent updates or creates wiki knowledge, checks candidates, and does not force a weak link.
- [ ] Confirm source, index, relationship type, and reciprocal-link validation pass.
- [ ] Confirm the success response contains only one sentence.

## macOS ingest

- [ ] Repeat the same flow in a clean macOS folder using `bash automation/run-vault-normalizer.sh` when the agent invokes the normalizer.
- [ ] Confirm the first-run runtime stays inside `.vault-runtime/` and source processing remains local.

## Query

- [ ] Ask one supported question and confirm the answer cites both wiki and raw paths.
- [ ] Ask an unsupported question and confirm the agent reports missing evidence without a web search.

## Failure cases

- [ ] A scanned or blank PDF stops with the OCR limitation.
- [ ] A legacy Office file stops as unsupported.
- [ ] A source outside the starter is rejected unless the user explicitly identifies it and the agent copies it into `inbox/`.
- [ ] A one-way or unresolved relationship prevents completion.

## External validation

- [ ] One person other than Aaron completes the workflow using only `START-HERE.md`.
- [ ] Record the operating system, AI client, release tag, source format, success or failure, and unclear instructions without source content.
