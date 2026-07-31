# Validation

## Stable-release checks

The `v1.0.0` release is considered stable when all of the following pass on the tagged commit:

1. `tests/validate-package.ps1` returns zero errors in GitHub Actions.
2. Required operating rules, empty folders, templates and synthetic examples are present.
3. No absolute personal path, credential pattern, private note, backup configuration or personal Vault content is detected.
4. A clean extracted copy preserves the required empty folders and the release ZIP checksum is published.

These checks establish package integrity and the clean-room publication boundary. They do not prove that an unfamiliar user can complete the workflow without clarification.

## Independent external validation

External usability is a separate evidence level. A run qualifies only when a person other than Aaron Huang:

1. downloads and extracts the tagged release into a new folder;
2. opens it in Obsidian without community plugins and in a fresh Codex session;
3. follows only `START-HERE.md` to complete one raw source → proposed wiki → approved wiki → cited answer loop;
4. records the operating system, client version, release tag, success or failure, unclear instructions and whether Codex waited for confirmation;
5. submits the record through a GitHub issue or pull request without private source material.

Status for `v1.0.0`: **awaiting first non-owner usability record**.

Stable means the reviewed clean-room package and contract are fixed. It does not mean externally adopted or suitable for enterprise governance.
