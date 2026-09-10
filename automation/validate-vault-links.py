#!/usr/bin/env python3
"""Validate source links, index membership, and reciprocal wiki relationships."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


RELATION_TYPES = {
    "extension", "extends", "example", "source", "method", "contrast", "conflict",
    "evolution", "same-project", "pending", "延伸", "案例", "來源", "方法", "對照",
    "衝突", "演進", "同一專案", "待確認",
}


def frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---\n", 4)
    return text[4:end] if end >= 0 else ""


def scalar(meta: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*['\"]?([^'\"\n]+)", meta)
    return match.group(1).strip() if match else ""


def list_values(meta: str, key: str) -> list[str]:
    match = re.search(rf"(?ms)^{re.escape(key)}:\s*\n((?:\s+-[^\n]*\n?)*)", meta)
    if not match:
        inline = re.search(rf"(?m)^{re.escape(key)}:\s*\[([^\]]*)\]", meta)
        if not inline:
            return []
        raw_values = inline.group(1).split(",")
    else:
        raw_values = [line.split("-", 1)[1] for line in match.group(1).splitlines() if "-" in line]
    values = []
    for value in raw_values:
        cleaned = value.strip().strip("'\"")
        if not cleaned:
            continue
        wiki = re.search(r"\[\[([^\]|]+)", cleaned)
        values.append((wiki.group(1) if wiki else cleaned).removesuffix(".md"))
    return values


def resolve_wiki(root: Path, value: str) -> Path | None:
    normalized = value.replace("\\", "/")
    direct = root / (normalized + ("" if normalized.endswith(".md") else ".md"))
    if direct.is_file() and "wiki" in direct.parts:
        return direct
    stem = Path(normalized).name
    matches = list((root / "wiki").rglob(f"{stem}.md"))
    return matches[0] if len(matches) == 1 else None


def wiki_target(path: Path) -> str:
    return path.stem


def source_referenced(meta: str, raw: Path, root: Path) -> bool:
    relative = raw.relative_to(root).as_posix()
    stem_path = relative.removesuffix(".md")
    return any(value in {relative, stem_path, raw.stem} for value in list_values(meta, "sources"))


def body_has_typed_relation(text: str, target: str) -> bool:
    for line in text.splitlines():
        if f"[[{target}]]" not in line and f"[[wiki/{target}]]" not in line:
            continue
        lowered = line.lower()
        if any(re.search(rf"\b{re.escape(kind)}\b", lowered) for kind in RELATION_TYPES if kind.isascii()):
            return True
        if any(kind in line for kind in RELATION_TYPES if not kind.isascii()):
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--raw", required=True)
    parser.add_argument("pages", nargs="+")
    args = parser.parse_args()

    root = Path(args.vault_root).expanduser().resolve()
    raw = (root / args.raw).resolve() if not Path(args.raw).is_absolute() else Path(args.raw).resolve()
    errors = []
    index = (root / "index.md").read_text(encoding="utf-8")

    if not raw.is_file() or raw.parent != root / "raw":
        errors.append("The normalized raw source is missing or outside raw/.")

    pages = []
    for value in args.pages:
        page = (root / value).resolve() if not Path(value).is_absolute() else Path(value).resolve()
        if not page.is_file() or root / "wiki" not in page.parents:
            errors.append(f"Wiki page is missing or outside wiki/: {value}")
        else:
            pages.append(page)

    for page in pages:
        text = page.read_text(encoding="utf-8")
        meta = frontmatter(text)
        if not source_referenced(meta, raw, root):
            errors.append(f"{page.relative_to(root)} does not cite {raw.relative_to(root)} in sources.")
        if f"[[{page.stem}]]" not in index and page.relative_to(root).as_posix() not in index:
            errors.append(f"{page.relative_to(root)} is not listed in index.md.")

        related = list_values(meta, "related")
        review = scalar(meta, "relation_review")
        if not related and review != "no-match":
            errors.append(f"{page.relative_to(root)} needs a related link or relation_review: no-match.")
        if related and review == "no-match":
            errors.append(f"{page.relative_to(root)} cannot use relation_review: no-match with related links.")

        for target_value in related:
            target = resolve_wiki(root, target_value)
            if target is None:
                errors.append(f"{page.relative_to(root)} has an unresolved or ambiguous related link: {target_value}")
                continue
            target_text = target.read_text(encoding="utf-8")
            target_related = list_values(frontmatter(target_text), "related")
            if wiki_target(page) not in {Path(value).name for value in target_related}:
                errors.append(f"Related link is not reciprocal: {page.stem} <-> {target.stem}")
            if not body_has_typed_relation(text, target.stem):
                errors.append(f"{page.relative_to(root)} does not state a relationship type for {target.stem}.")

    if errors:
        print(json.dumps({"status": "error", "errors": errors}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps({"status": "passed", "pages": len(pages)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
