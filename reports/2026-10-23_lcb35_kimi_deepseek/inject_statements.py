"""Add the official statements to the published 10-23 site (coding-eval archive/2026-10-23/), which site.py can no
longer rebuild without the run copies: each p/<id>.html gets the statement block (statement_block.py) after its
"查看原题" button, the footer and the problem list note stop saying that only summaries are shown, and the stylesheet
gets the block's rules. Running it again changes nothing.

  python3 inject_statements.py <coding-eval checkout>/archive/2026-10-23
"""
import glob
import os
import sys

import statement_block as sb

ANCHOR = 'target="_blank" rel="noopener">查看原题</a></p>'


def main(site):
    st = sb.load()
    pages = sorted(glob.glob(os.path.join(site, "p", "*.html")))
    assert len(pages) == len(st), (len(pages), len(st))
    added = 0
    for path in pages:
        q = os.path.basename(path)[:-5]
        doc = open(path, encoding="utf-8").read()
        if sb.MARK not in doc:
            assert doc.count(ANCHOR) == 1, path
            doc = doc.replace(ANCHOR, ANCHOR + "\n" + sb.render(st[q]), 1)
            added += 1
        open(path, "w", encoding="utf-8").write(doc)
    footers = 0
    for path in glob.glob(os.path.join(site, "*.html")) + pages:
        doc = open(path, encoding="utf-8").read()
        new = doc.replace(sb.FOOTER_OLD, sb.FOOTER_NEW).replace(sb.NOTE_OLD, sb.NOTE_NEW)
        if new != doc:
            footers += 1
            open(path, "w", encoding="utf-8").write(new)
    css = os.path.join(site, "assets", "style.css")
    doc = open(css, encoding="utf-8").read()
    if "statement_block.py" not in doc:
        open(css, "a", encoding="utf-8").write(sb.CSS)
    print(f"statements added to {added} of {len(pages)} problem pages; footer/note updated in {footers} pages")


if __name__ == "__main__":
    main(sys.argv[1])
