#!/usr/bin/env python3
"""Cross-platform smoke tests for multi-format ingest and relationship validation."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from pptx import Presentation
from pypdf import PdfWriter
from reportlab.pdfgen import canvas


PACKAGE = Path(__file__).resolve().parents[1]
NORMALIZER = PACKAGE / "automation" / "normalize-vault-source.py"
VALIDATOR = PACKAGE / "automation" / "validate-vault-links.py"
WINDOWS_WRAPPER = PACKAGE / "automation" / "run-vault-normalizer.ps1"
SHELL_WRAPPER = PACKAGE / "automation" / "run-vault-normalizer.sh"


def run_normalizer(source: Path, vault: Path, slug: str) -> dict:
    completed = subprocess.run(
        [sys.executable, str(NORMALIZER), str(source), "--vault-root", str(vault), "--slug", slug],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return json.loads(completed.stdout)


def write_fixture_wiki(vault: Path, raw_name: str) -> tuple[Path, Path]:
    concepts = vault / "wiki" / "concepts"
    concepts.mkdir(parents=True)
    page_a = concepts / "source-grounding.md"
    page_b = concepts / "knowledge-relationships.md"
    page_a.write_text(
        f'''---
type: concept
status: active
updated: 2026-09-10
relation_review: linked
sources:
  - "[[raw/{raw_name}]]"
related:
  - "[[knowledge-relationships]]"
---

# Source grounding

## Relationships

- [[knowledge-relationships]] — method: source grounding constrains relationship claims.
''',
        encoding="utf-8",
    )
    page_b.write_text(
        f'''---
type: concept
status: active
updated: 2026-09-10
relation_review: linked
sources:
  - "[[raw/{raw_name}]]"
related:
  - "[[source-grounding]]"
---

# Knowledge relationships

## Relationships

- [[source-grounding]] — method: relationship claims retain their source boundary.
''',
        encoding="utf-8",
    )
    (vault / "index.md").write_text(
        "# Knowledge index\n\n- [[source-grounding]]\n- [[knowledge-relationships]]\n",
        encoding="utf-8",
    )
    return page_a, page_b


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="knowledge-starter-v2-", dir=PACKAGE / "tests") as temp:
        vault = Path(temp)
        inbox = vault / "inbox"
        raw = vault / "raw"
        inbox.mkdir()
        raw.mkdir()

        text = inbox / "sample.txt"
        text.write_text("Source-grounded test note.", encoding="utf-8")

        csv_source = inbox / "sample.csv"
        csv_source.write_text('Item,Note\nTest,"first line\nsecond line"\n', encoding="utf-8")

        docx = inbox / "sample.docx"
        document = Document()
        document.add_heading("Document heading", level=1)
        document.add_paragraph("Document evidence sentence.")
        document.save(docx)

        pptx = inbox / "sample.pptx"
        presentation = Presentation()
        slide = presentation.slides.add_slide(presentation.slide_layouts[1])
        slide.shapes.title.text = "Slide heading"
        slide.placeholders[1].text = "Slide evidence sentence."
        presentation.save(pptx)

        xlsx = inbox / "sample.xlsx"
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Evidence"
        sheet.append(["Item", "Value"])
        sheet.append(["Test", 42])
        workbook.save(xlsx)

        text_pdf = inbox / "sample.pdf"
        pdf_canvas = canvas.Canvas(str(text_pdf))
        pdf_canvas.drawString(72, 720, "PDF evidence sentence.")
        pdf_canvas.save()

        blank_pdf = inbox / "blank.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        with blank_pdf.open("wb") as handle:
            writer.write(handle)

        cases = [
            (text, "text-source", "Source-grounded test note."),
            (csv_source, "csv-source", "first line<br>second line"),
            (docx, "docx-source", "Document evidence sentence."),
            (pptx, "pptx-source", "Slide evidence sentence."),
            (xlsx, "xlsx-source", "| Test | 42 |"),
            (text_pdf, "pdf-source", "PDF evidence sentence."),
        ]
        results = []
        for source, slug, expected in cases:
            result = run_normalizer(source, vault, slug)
            assert result["status"] == "created", result
            output = Path(result["raw_path"])
            content = output.read_text(encoding="utf-8")
            assert expected in content, (source.name, expected)
            assert "source_path: \"inbox/" in content
            duplicate = run_normalizer(source, vault, slug)
            assert duplicate["status"] == "duplicate", duplicate
            results.append(result)

        outside = Path(temp).parent / "outside-source.txt"
        outside.write_text("outside", encoding="utf-8")
        try:
            blocked = subprocess.run(
                [sys.executable, str(NORMALIZER), str(outside), "--vault-root", str(vault)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            assert blocked.returncode == 1
            assert "inside this starter folder" in blocked.stderr
        finally:
            outside.unlink(missing_ok=True)

        blank = subprocess.run(
            [sys.executable, str(NORMALIZER), str(blank_pdf), "--vault-root", str(vault)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert blank.returncode == 1
        assert "OCR is not configured" in blank.stderr

        legacy = inbox / "legacy.doc"
        legacy.write_bytes(b"unsupported")
        unsupported = subprocess.run(
            [sys.executable, str(NORMALIZER), str(legacy), "--vault-root", str(vault)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert unsupported.returncode == 1
        assert "Unsupported format: .doc" in unsupported.stderr

        first_raw = Path(results[0]["raw_path"])
        page_a, page_b = write_fixture_wiki(vault, first_raw.stem)
        validation = subprocess.run(
            [
                sys.executable,
                str(VALIDATOR),
                "--vault-root",
                str(vault),
                "--raw",
                str(first_raw),
                str(page_a),
                str(page_b),
            ],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert json.loads(validation.stdout)["status"] == "passed"

        no_match = vault / "wiki" / "concepts" / "standalone-topic.md"
        no_match.write_text(
            f'''---
type: concept
status: active
updated: 2026-09-10
relation_review: no-match
sources:
  - "[[raw/{first_raw.stem}]]"
related: []
---

# Standalone topic
''',
            encoding="utf-8",
        )
        with (vault / "index.md").open("a", encoding="utf-8") as handle:
            handle.write("- [[standalone-topic]]\n")
        no_match_validation = subprocess.run(
            [sys.executable, str(VALIDATOR), "--vault-root", str(vault), "--raw", str(first_raw), str(no_match)],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert json.loads(no_match_validation.stdout)["status"] == "passed"

        page_b.write_text(page_b.read_text(encoding="utf-8").replace('  - "[[source-grounding]]"', "  - \"[[missing-page]]\""), encoding="utf-8")
        invalid = subprocess.run(
            [sys.executable, str(VALIDATOR), "--vault-root", str(vault), "--raw", str(first_raw), str(page_a)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert invalid.returncode == 1
        assert "not reciprocal" in invalid.stderr

        wrapper_source = inbox / "wrapper.txt"
        wrapper_source.write_text("Wrapper evidence.", encoding="utf-8")
        environment = os.environ.copy()
        environment["VAULT_PYTHON"] = sys.executable
        if os.name == "nt":
            wrapped = subprocess.run(
                [
                    "powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                    str(WINDOWS_WRAPPER), str(wrapper_source), "-Slug", "wrapper-source", "-VaultRoot", str(vault),
                ],
                check=True,
                capture_output=True,
                text=True,
                encoding="utf-8",
                env=environment,
            )
            assert json.loads(wrapped.stdout)["status"] == "created"
        else:
            environment["VAULT_ROOT"] = str(vault)
            wrapped = subprocess.run(
                ["bash", str(SHELL_WRAPPER), str(wrapper_source), "wrapper-source"],
                check=True,
                capture_output=True,
                text=True,
                encoding="utf-8",
                env=environment,
            )
            assert json.loads(wrapped.stdout)["status"] == "created"

    print("Knowledge Starter v2 multi-format and link tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
