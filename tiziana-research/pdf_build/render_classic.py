#!/usr/bin/env python3
"""Build and print the classic-layout note.

Page 1 and pages 2 onwards are printed in separate passes (page 1 has no running header) and
merged. The "See page N" line on page 1 is set from the page the disclosures land on.

usage: python3 render_classic.py <report.md> <shared.json> <classic.json> <tlsa.csv> <xbi.csv> <out.html> <out.pdf>
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
MARK = "Important Disclosures"


def find_page(pdf, text):
    for i, p in enumerate(PdfReader(pdf).pages):
        if text in (p.extract_text() or ""):
            return i
    raise SystemExit(f"'{text}' not found in {pdf}")


def main(report, shared, classic, tlsa, xbi, out_html, out_pdf):
    cfg = json.loads(Path(classic).read_text())
    header = json.dumps(cfg["header"])

    def build(disc_page):
        subprocess.run([sys.executable, str(HERE / "build_classic.py"), report, shared, classic, out_html, tlsa, xbi,
                        str(disc_page)], check=True)

    def print_pass(mode, out):
        subprocess.run(["node", str(HERE / "print_classic.js"), out_html, out, mode, header], check=True)

    with tempfile.TemporaryDirectory() as td:
        first, rest = f"{td}/first.pdf", f"{td}/rest.pdf"
        build("?")
        print_pass("rest", rest)
        disc = find_page(rest, MARK) + 2  # the rest pass starts at page 2
        build(disc)
        print_pass("first", first)
        print_pass("rest", rest)
        assert find_page(rest, MARK) + 2 == disc, "disclosures moved between passes"
        assert len(PdfReader(first).pages) == 1, "page 1 pass printed more than one page"
        w = PdfWriter()
        for src in (first, rest):
            for p in PdfReader(src).pages:
                w.add_page(p)
        meta = cfg.get("pdf_meta", {})
        w.add_metadata({"/Title": cfg["doc_title"], "/Author": meta.get("author", ""),
                        "/Subject": meta.get("subject", "")})
        with open(out_pdf, "wb") as fh:
            w.write(fh)
    n = len(PdfReader(out_pdf).pages)
    print(f"wrote {out_pdf}: {n} pages; disclosures on page {disc}")


if __name__ == "__main__":
    main(*sys.argv[1:])
