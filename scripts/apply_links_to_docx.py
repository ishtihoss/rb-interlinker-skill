#!/usr/bin/env python3
"""Apply hyperlinks to a .docx file at verbatim anchor positions.

Usage:
    python3 apply_links_to_docx.py INPUT.docx LINKS.json OUTPUT.docx

LINKS.json format:
    [
      {"anchor": "exact verbatim phrase from body", "url": "https://..."},
      ...
    ]

Implementation note: this script uses python-docx for the actual XML
manipulation. Earlier versions did the XML surgery by hand (either via
xml.etree.ElementTree or pure-string manipulation). Both produced output
that python-docx could parse but Word's recovery path rejected as
"unreadable content," silently stripping the hyperlinks. python-docx
regenerates several metadata files (docProps/core.xml, [Content_Types].xml
in a slightly different order, LF instead of CRLF after XML declarations,
etc.) in a way Word accepts.

If python-docx is not available in the system Python (PEP 668 prevents
the global pip install on most modern macOS/Linux installs), the script
auto-bootstraps a venv at ~/.claude/skills/rb-interlinker/.venv/ on first
run and re-execs itself.
"""
import json
import os
import subprocess
import sys

VENV_DIR = os.path.expanduser("~/.claude/skills/rb-interlinker/.venv")
VENV_PY = os.path.join(VENV_DIR, "bin", "python3")


def _ensure_python_docx():
    """Make sure python-docx is importable; if not, create a venv and re-exec."""
    try:
        import docx  # noqa: F401
        return
    except ImportError:
        pass

    # Are we already inside the venv? If so and import still failed, that's a
    # real error — don't loop forever.
    if sys.executable == VENV_PY:
        print(
            "ERROR: python-docx not installed in the venv at "
            f"{VENV_DIR}. Try: rm -rf {VENV_DIR} and re-run.",
            file=sys.stderr,
        )
        sys.exit(2)

    if not os.path.exists(VENV_PY):
        print(
            f"First-time setup: creating venv at {VENV_DIR} and installing python-docx...",
            file=sys.stderr,
        )
        os.makedirs(os.path.dirname(VENV_DIR), exist_ok=True)
        subprocess.check_call([sys.executable, "-m", "venv", VENV_DIR])
        pip = os.path.join(VENV_DIR, "bin", "pip")
        subprocess.check_call([pip, "install", "--quiet", "python-docx"])

    # Re-exec using the venv's python.
    os.execv(VENV_PY, [VENV_PY] + sys.argv)


_ensure_python_docx()

import docx  # noqa: E402
from docx.opc.constants import RELATIONSHIP_TYPE as RT  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.oxml.shared import OxmlElement  # noqa: E402


def insert_hyperlink_in_paragraph(paragraph, anchor, url):
    """Find the earliest run in `paragraph` whose text fully contains `anchor`
    and split it: before-run, hyperlink-wrapped run with Hyperlink style, and
    after-run. Returns True on success.

    Skips runs that are already inside a <w:hyperlink> element.
    """
    for run in list(paragraph.runs):
        # Skip runs already wrapped in a hyperlink.
        if run._element.getparent().tag == qn("w:hyperlink"):
            continue
        if anchor not in run.text:
            continue

        idx = run.text.index(anchor)
        before = run.text[:idx]
        anchor_text = run.text[idx : idx + len(anchor)]
        after = run.text[idx + len(anchor) :]

        # Register the URL as an External hyperlink relationship.
        r_id = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)

        # Truncate the original run to just the "before" piece.
        run.text = before

        # Build <w:hyperlink r:id=... w:history="1">
        #         <w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr>
        #             <w:t xml:space="preserve">ANCHOR</w:t>
        #         </w:r>
        #       </w:hyperlink>
        hyperlink_el = OxmlElement("w:hyperlink")
        hyperlink_el.set(qn("r:id"), r_id)
        hyperlink_el.set(qn("w:history"), "1")

        anchor_r = OxmlElement("w:r")
        anchor_rPr = OxmlElement("w:rPr")
        anchor_rStyle = OxmlElement("w:rStyle")
        anchor_rStyle.set(qn("w:val"), "Hyperlink")
        anchor_rPr.append(anchor_rStyle)
        anchor_r.append(anchor_rPr)
        anchor_t = OxmlElement("w:t")
        anchor_t.text = anchor_text
        anchor_t.set(qn("xml:space"), "preserve")
        anchor_r.append(anchor_t)
        hyperlink_el.append(anchor_r)

        # Insert the hyperlink immediately after the (now truncated) original run.
        run._element.addnext(hyperlink_el)

        # If there is post-anchor text, add a new run for it after the hyperlink.
        if after:
            after_r = OxmlElement("w:r")
            after_t = OxmlElement("w:t")
            after_t.text = after
            after_t.set(qn("xml:space"), "preserve")
            after_r.append(after_t)
            hyperlink_el.addnext(after_r)

        return True

    return False


def main():
    if len(sys.argv) != 4:
        print(
            "Usage: apply_links_to_docx.py INPUT.docx LINKS.json OUTPUT.docx",
            file=sys.stderr,
        )
        sys.exit(2)
    input_docx, links_json_path, output_docx = sys.argv[1], sys.argv[2], sys.argv[3]

    with open(links_json_path, "r", encoding="utf-8") as f:
        links = json.load(f)

    d = docx.Document(input_docx)

    applied = 0
    warnings = []
    for link in links:
        anchor = link["anchor"]
        url = link["url"]
        placed = False
        for p in d.paragraphs:
            if anchor in p.text and insert_hyperlink_in_paragraph(p, anchor, url):
                placed = True
                break
        if placed:
            applied += 1
        else:
            warnings.append(f'anchor not found in a single run: "{anchor}"')

    d.save(output_docx)

    print(f"Applied {applied}/{len(links)} links → {output_docx}")
    for w in warnings:
        print(f"  WARNING: {w}", file=sys.stderr)
    if warnings:
        sys.exit(1)


if __name__ == "__main__":
    main()
