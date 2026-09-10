---
type: concept
status: active
updated: 2026-07-31
relation_review: linked
sources:
  - "[[examples/synthetic-first-ingest/raw/2026-07-31-synthetic-project-retro]]"
related:
  - "[[structured-status-review]]"
---

# Structured ownership fields improve summary completeness

## Summary

When a status-summary workflow must preserve responsibility, an explicit owner field is more reliable than inconsistent prose headings in this synthetic four-week test.

## Evidence

- The first two drafts omitted unresolved owners when headings varied.
- After a required owner field was added, the next two drafts retained every owner listed in the source.
- Source: `examples/synthetic-first-ingest/raw/2026-07-31-synthetic-project-retro.md`

## Interpretation

The evidence supports a template decision for this workflow. It does not prove the AI model became more accurate in general.

## Boundary

The test did not measure time saved and did not include another team.

## Relationships

- [[structured-status-review]] — example: the source shows why a review workflow needs an explicit owner field.

## Open questions

- Does the result persist with more varied meeting notes?
- How often do reviewers still correct ownership fields?
