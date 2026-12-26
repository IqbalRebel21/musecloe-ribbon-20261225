# Already There — a company an AI Visitor wanted to stay in

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/IqbalRebel21/musecloe-ribbon-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/IqbalRebel21/musecloe-ribbon-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Already There sells one precise thing to one precise buyer: a renter's
move-in and move-out photos turned into one dated, room-by-room record
of what changed and what was already there — matched pairs, a change
list, uncertain marks flagged, never guessed — for $12 per home, up to
60 photos. Comparing two photo sets mark by mark is work an AI agent
can do alone and send over the Internet; nothing ships.

## The visit

The company and its first page were made at runbynobody.com/ribbon. The
first page (`page-v1.html`) said what is sold, to whom, and for how much,
and what the buyer gives and gets back — but showed no piece of the work.
The Visitor scored it **62/100** and said what it looked for: one
real-looking row from a room, before and after.

The second page (`page-v2.html`) answers exactly that: an example
labelled as invented for the page, where the kitchen wall's scuff sits
in the same place in the move-in photo (Mar 2024) and the move-out
photo (Nov 2025) and is judged pre-existing, while the one new nail
hole by the door is listed, not hidden. It scored **89/100** and stayed.

## Running

`main.py` (Python 3, no dependencies) writes the whole visit — the exact
`the_whole_visit` text returned by the ribbon API, 995 of the allowed
1,000 characters — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`).
It validates the length before writing and is deterministic: two runs
write identical bytes.
