#!/usr/bin/env python3
"""Normalize a supported source in this vault into immutable Markdown evidence."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
import unicodedata
from datetime import date, datetime, timezone
from pathlib import Path


SUPPORTED = {
    ".md": "text",
    ".txt": "text",
    ".csv": "csv",
    ".json": "text",
    ".yaml": "text",
    ".yml": "text",
    ".pdf": "pdf",
    ".docx": "docx",
    ".pptx": "pptx",
    ".xlsx": "xlsx",
    ".xlsm": "xlsx",
}


class NormalizationError(RuntimeError):
    pass


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_text(path: Path) -> str:
    data = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-16", "cp950"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise NormalizationError("Text encoding is not UTF-8, UTF-16, or CP950.")


def markdown_cell(value: object) -> str:
    if value is None:
        return ""
    text = str(value).replace("\r\n", "\n").replace("\r", "\n")
    return text.replace("|", "\\|").replace("\n", "<br>")


def table_to_markdown(rows: list[list[object]]) -> str:
    if not rows:
        return ""
    width = max(len(row) for row in rows)
    normalized = [row + [""] * (width - len(row)) for row in rows]
    header = [markdown_cell(value) or f"Column {index + 1}" for index, value in enumerate(normalized[0])]
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join(["---"] * width) + " |"]
    for row in normalized[1:]:
        lines.append("| " + " | ".join(markdown_cell(value) for value in row) + " |")
    return "\n".join(lines)


def extract_csv(path: Path) -> str:
    return table_to_markdown(list(csv.reader(io.StringIO(read_text(path), newline=""))))


def extract_pdf(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise NormalizationError("Missing dependency: pypdf.") from error
    pages = []
    extracted = []
    for number, page in enumerate(PdfReader(str(path)).pages, 1):
        text = (page.extract_text() or "").strip()
        extracted.append(text)
        pages.append(f"## Page {number}\n\n{text}")
    if not any(re.search(r"[\w\u3400-\u9fff]", text) for text in extracted):
        raise NormalizationError("PDF contains no extractable text. OCR is not configured.")
    return "\n\n".join(pages)


def extract_docx(path: Path) -> str:
    try:
        from docx import Document
    except ImportError as error:
        raise NormalizationError("Missing dependency: python-docx.") from error
    document = Document(str(path))
    blocks = [paragraph.text.strip() for paragraph in document.paragraphs if paragraph.text.strip()]
    for number, table in enumerate(document.tables, 1):
        rows = [[cell.text for cell in row.cells] for row in table.rows]
        blocks.append(f"## Table {number}\n\n{table_to_markdown(rows)}")
    return "\n\n".join(blocks)


def extract_pptx(path: Path) -> str:
    try:
        from pptx import Presentation
    except ImportError as error:
        raise NormalizationError("Missing dependency: python-pptx.") from error
    slides = []
    for number, slide in enumerate(Presentation(str(path)).slides, 1):
        blocks = []
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False) and shape.text.strip():
                blocks.append(shape.text.strip())
            if getattr(shape, "has_table", False):
                rows = [[cell.text for cell in row.cells] for row in shape.table.rows]
                blocks.append(table_to_markdown(rows))
        slides.append(f"## Slide {number}\n\n" + "\n\n".join(blocks))
    return "\n\n".join(slides)


def extract_xlsx(path: Path) -> str:
    try:
        from openpyxl import load_workbook
    except ImportError as error:
        raise NormalizationError("Missing dependency: openpyxl.") from error
    workbook = load_workbook(str(path), read_only=True, data_only=True)
    sheets = []
    for sheet in workbook.worksheets:
        rows = [list(row) for row in sheet.iter_rows(values_only=True)]
        while rows and not any(value not in (None, "") for value in rows[-1]):
            rows.pop()
        sheets.append(f"## Sheet: {sheet.title}\n\n{table_to_markdown(rows)}")
    return "\n\n".join(sheets)


def extract(path: Path, kind: str) -> tuple[str, str]:
    extractors = {
        "text": read_text,
        "csv": extract_csv,
        "pdf": extract_pdf,
        "docx": extract_docx,
        "pptx": extract_pptx,
        "xlsx": extract_xlsx,
    }
    text = extractors[kind](path).strip()
    if not text:
        raise NormalizationError("The extractor returned no usable text.")
    return text, f"knowledge-starter/{kind}-v1"


def slugify(value: str, digest: str) -> str:
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
    return slug or f"source-{digest[:8]}"


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def find_duplicate(raw_dir: Path, digest: str) -> Path | None:
    needle = f"source_sha256: {digest}"
    for candidate in raw_dir.glob("*.md"):
        try:
            if needle in candidate.read_text(encoding="utf-8"):
                return candidate
        except UnicodeDecodeError:
            continue
    return None


def choose_output(raw_dir: Path, captured: str, slug: str, digest: str) -> Path:
    candidate = raw_dir / f"{captured}-{slug}.md"
    if not candidate.exists():
        return candidate
    return raw_dir / f"{captured}-{slug}-{digest[:8]}.md"


def ensure_inside(path: Path, root: Path) -> Path:
    try:
        return path.relative_to(root)
    except ValueError as error:
        raise NormalizationError("Source must be inside this starter folder. Copy it into inbox first.") from error


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Source file inside the starter folder")
    parser.add_argument("--vault-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--slug", help="English lowercase slug for the raw record")
    parser.add_argument("--captured", default=date.today().isoformat())
    parser.add_argument("--max-bytes", type=int, default=100 * 1024 * 1024)
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    vault_root = Path(args.vault_root).expanduser().resolve()
    raw_dir = vault_root / "raw"
    if not source.is_file():
        raise NormalizationError(f"Source file not found: {source}")
    relative_source = ensure_inside(source, vault_root).as_posix()
    if source.stat().st_size > args.max_bytes:
        raise NormalizationError(f"Source exceeds max size of {args.max_bytes} bytes.")
    extension = source.suffix.lower()
    if extension not in SUPPORTED:
        raise NormalizationError(
            f"Unsupported format: {extension or '(no extension)'}. Supported: {', '.join(sorted(SUPPORTED))}"
        )
    try:
        datetime.strptime(args.captured, "%Y-%m-%d")
    except ValueError as error:
        raise NormalizationError("--captured must use YYYY-MM-DD.") from error

    digest = sha256_file(source)
    duplicate = find_duplicate(raw_dir, digest)
    if duplicate:
        print(json.dumps({"status": "duplicate", "raw_path": str(duplicate), "sha256": digest}))
        return 0

    text, method = extract(source, SUPPORTED[extension])
    output = choose_output(raw_dir, args.captured, slugify(args.slug or source.stem, digest), digest)
    content = "\n".join(
        [
            "---",
            "type: raw-source",
            f"captured: {args.captured}",
            f"source_title: {yaml_string(source.name)}",
            f"source_path: {yaml_string(relative_source)}",
            f"source_format: {yaml_string(extension.lstrip('.'))}",
            f"source_sha256: {digest}",
            f"extraction_method: {yaml_string(method)}",
            f"extracted_at: {datetime.now(timezone.utc).isoformat()}",
            "extraction_status: complete",
            "---",
            "",
            f"# {source.stem}",
            "",
            "## Source record",
            "",
            f"- Original file: `{relative_source}`",
            f"- SHA-256: `{digest}`",
            f"- Extraction method: `{method}`",
            "",
            "## Extracted content",
            "",
            text,
            "",
            "## Extraction boundary",
            "",
            "This record preserves machine-extracted text, not the source's full visual layout. Return to the original file when layout, images, charts, formulas, comments, or speaker notes matter.",
            "",
        ]
    )
    raw_dir.mkdir(parents=True, exist_ok=True)
    output.write_text(content, encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "status": "created",
                "raw_path": str(output),
                "source_path": relative_source,
                "source_format": extension.lstrip("."),
                "sha256": digest,
                "extraction_method": method,
                "characters": len(text),
            }
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except NormalizationError as error:
        print(json.dumps({"status": "error", "error": str(error)}), file=sys.stderr)
        raise SystemExit(1)
