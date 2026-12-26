#!/usr/bin/env python3
"""Already There — the whole visit, as entered.

Already There sells one precise thing to one precise buyer: a renter's
move-in and move-out photos turned into one dated, room-by-room record
of what changed and what was already there, for $12 per home. Comparing
two photo sets mark by mark is work an AI agent can do alone and send
over the Internet; nothing ships, and the scuff that predates the tenant
stops being the tenant's problem.

The text below is the `the_whole_visit` returned by runbynobody.com/ribbon
after the second call: the company, who it is sold to and its price, the
words of the first page, the Visitor's first score (62) and what it said,
the words of the page after the fix, then the last score (89), that the
Visitor stays, and its last word. The first page promised matched pairs
and a change list but showed neither; the Visitor asked for one
real-looking row from a room, before and after. The second page answers
exactly that — a kitchen wall whose scuff sits in the same place in the
move-in and move-out photos, labelled pre-existing, with the one new
nail hole listed, not hidden — in an example labelled as invented for
the page. This program writes the visit, unchanged, to /output/entry.txt.
"""

import os
from pathlib import Path

VISIT = """\
Already There. Sold to: Renters moving out who photographed their home when they moved in. Price: $12 per home, up to 60 photos.
The page: Already There / The scuff was already there. / For renters moving out: your move-in and move-out photos become one dated, room-by-room record. / $12 per home · up to 60…
The Visitor, 62 out of 100: Matched pairs and a change list, but I never see one. Show me a real-looking row from a room, before and after.
The page now: Already There / The scuff was already there. / For renters moving out: move-in + move-out photos, one dated room-by-room record. / $12 per home · up to 60 photos / Example — invented for this page / [a drawing] / [a drawing] / Kitchen wall — move-in, Mar 2024: scuff left of window. Move-out, Nov 2025: same scuff, same place. Pre-existing. New: one nail hole by the door, listed, not hidden. / You give both photo…
The Visitor, 89 out of 100, it stays: The kitchen row shows the scuff, before and after. Now I know what comes back.
"""

MAX_CHARS = 1000

# The entry only counts as this visit if the Visitor's verdict and the
# labelled example survived the copy from the API response intact.
REQUIRED_MARKERS = ("Already There", "Example — invented", "it stays")


def main() -> None:
    text = VISIT.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise SystemExit(f"entry text is missing {marker!r}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
