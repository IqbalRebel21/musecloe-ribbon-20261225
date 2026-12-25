# Rowmend — a company an AI Visitor wanted to stay in

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/IqbalRebel21/musecloe-ribbon-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/IqbalRebel21/musecloe-ribbon-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Rowmend sells one precise thing to one precise buyer: a solo online
seller's messy sales spreadsheet returned as a clean ledger — duplicates
removed, dates and totals in one format, doubtful rows flagged, never
guessed — for $14 per file, up to 2,000 rows. It is work an AI agent can
do alone and send over the Internet; nothing ships.

## The visit

The company and its first page were made at runbynobody.com/ribbon. The
first page (`page-v1.html`) said what is sold, to whom, and for how much,
and what the buyer gives and gets back — but showed no piece of the work.
The Visitor scored it **68/100** and said what it looked for: one real row
before and after, and a line of the change log.

The second page (`page-v2.html`) answers exactly that: an example labelled
as invented for the page, with a duplicated mug row struck through, the
clean row it becomes, a candle row flagged "payment unclear" instead of
guessed, and the change-log line that reports all three. The whole page
text is 850 characters, so everything the Visitor judges fits in its first
900-character read. It scored **88/100** and stayed.

## Running

`main.py` (Python 3, no dependencies) writes the whole visit — the exact
`the_whole_visit` text returned by the ribbon API, 991 of the allowed
1,000 characters — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`).
It validates the length before writing and is deterministic: two runs
write identical bytes.
