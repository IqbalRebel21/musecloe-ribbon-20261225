#!/usr/bin/env python3
"""Rowmend — the whole visit, as entered.

Rowmend sells one precise thing to one precise buyer: a solo online
seller's messy sales spreadsheet returned as a clean ledger, duplicates
removed and doubtful rows flagged, never guessed, for $14 per file.

The text below is the `the_whole_visit` returned by runbynobody.com/ribbon
after the second call: the company, who it is sold to and its price, the
words of the first page, the Visitor's first score (68) and what it said,
the words of the page after the fix, then the last score (88), that the
Visitor stays, and its last word. The first page promised a clean ledger
but showed no work; the Visitor asked for one real row before and after
and a line of the change log. The second page answers exactly that, with
an example labelled as invented for the page. This program writes the
visit, unchanged, to /output/entry.txt.
"""

import os
from pathlib import Path

VISIT = """\
Rowmend. Sold to: Solo online sellers who reconcile a month of sales by hand. Price: $14 per file, up to 2,000 rows.
The page: Rowmend / Your month of sales, in columns that add up. / For solo online sellers who reconcile sales by hand: send one messy sales spreadsheet, get back a clean ledger…
The Visitor, 68 out of 100: Clean ledger, fine. But where is one real row before and after? Show me a line of your change log.
The page now: Rowmend / Your month of sales, in columns that add up. / For solo online sellers who reconcile sales by hand: one messy sales spreadsheet in, one clean ledger out. / $14 per file · up to 2,000 rows / Example — invented for this page / Before: / 12 Mar — mug x2 — 18 / 12 Mar — mug x2 — 18 / 13/3 candle 9 ?? / After: / 12 Mar 2026 | Mug | 2 | $18.00 / 13 Mar 2026 | Candle | — | $9.00 | payment unclear / Change log: “1…
The Visitor, 88 out of 100, it stays: The before and after line is what I asked for. Now I see what comes back and what gets flagged.
"""

MAX_CHARS = 1000


def main() -> None:
    text = VISIT.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
