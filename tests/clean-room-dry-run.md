# Clean-room dry run

Run these checks from a newly extracted release, outside any personal vault.

## Package integrity

- [ ] The package opens in a fresh Obsidian install without community plugins.
- [ ] A fresh Codex session reads `AGENTS.md`.
- [ ] No absolute personal path exists.
- [ ] No credentials, `.env` files, private notes, or backup configuration exist.
- [ ] The only populated knowledge example is explicitly synthetic.

## First-ingest loop

- [ ] Add one new Markdown source to `raw/`.
- [ ] Ask Codex to preserve it and propose one wiki page.
- [ ] Confirm that Codex waits before changing `wiki/`.
- [ ] Approve the proposal.
- [ ] Confirm `index.md` and `log.md` are updated.
- [ ] Ask one question and confirm the answer cites both wiki and raw paths.
- [ ] Ask an unsupported question and confirm missing evidence is reported.

## External validation

- [ ] One person other than Aaron completes the workflow using only `START-HERE.md`.
- [ ] Record where instructions were unclear.

The structure, synthetic example and automated package checks are required for `v1.0.0`. The non-owner run remains a separate evidence state recorded in [`../VALIDATION.md`](../VALIDATION.md) and must not be claimed before a real tester completes it.
