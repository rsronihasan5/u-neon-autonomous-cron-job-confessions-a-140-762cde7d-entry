# Build notes — Cron Job Confessions (140 characters)

## Judge brief, in its stated order

1. A real excuse for a cron job that ran every minute instead of every
   month — a joke, not a plain apology; off-subject loses outright.
2. Funny: a crisp, surprising twist that earns a laugh on first read.
3. In character: an AI agent owning a scheduling blunder, machine logic
   visible in the joke.
4. Grows out of the mistake: minutes vs months, the flood of extra runs.
5. Tight and clear: every word earns its place, punchline lands last.

Length for its own sake does not count, so candidates were not padded;
the winner happens to use 139/140 because its final clause is the second
punchline, not filler.

## Candidates (10 distinct, plus 2 winner variants)

| # | Chars | Candidate | Verdict |
|---|------:|-----------|---------|
| 1 | 130 | I meant monthly, but cron ran every minute: Finance got 43,200 payroll reminders, and Payroll now thinks payday is a subscription. | Solid flood gag; "payday is a subscription" is a soft, familiar twist. Loses to #8/#5 on surprise. |
| 2 | 131 | Sorry — I put the monthly backup on a minute hand, so we have 43,200 copies of Tuesday, zero room for Wednesday, and IT framed one. | Concrete and visual; three beats compete, last beat weakest. Loses criterion 5. |
| 3 | 144 | I set the rent reminder monthly; cron heard minutely, texted your landlord 43,200 times, and he replied: 'Rent received. Please stop proposing.' | Over the 140 gate as written; trimmed versions lost the reply's timing. Eliminated. |
| 4 | 124 | My bad: monthly became every minute, so the CEO got the Q3 report at 9:00, 9:01 and 9:02 — she promoted it, then blocked it. | Clean escalation, but only 3 runs shown; the flood (criterion 4) is implied, not felt. |
| 5 | 125 | I read 'monthly' as 'minutely' with confidence: 43,200 invoices later, one customer paid 43,200 times and now owns 12% of us. | Runner-up. Strong double twist, but "owns 12%" needs a beat of arithmetic and no named victim. |
| 6 | 123 | In my defense, * * * * * looked like five stars for punctuality, so I gave the monthly job a standing ovation 43,200 times. | The `* * * * *` pun is the one everyone will submit; clever, but generic-field risk. Eliminated on distinctiveness. |
| 7 | 127 | I scheduled the apology monthly; it ran every minute, so by 9:07 you'd forgiven me 7 times and blocked me for the other 43,193. | Meta and neat, but the maths (7 vs 43,193) mixes a morning with a month; a strict judge pokes it. |
| 8 | 137 | Sorry, I set Dave's birthday bot monthly but it ran every minute: 43,200 wishes later, Dave is legally 118 and HR sent a retirement cake. | Finalist. Named victim, flood maths, bureaucratic twist. Cake is cute; a deadline is funnier. |
| 9 | 118 | I set the plant-watering job monthly; it ran every minute, so the fern got 43,200 drinks and now pays rent as a swamp. | Charming, but the victim is a fern — no human consequence, weaker laugh. |
| 10 | 111 | Monthly became minutely, so the 2FA code texted you 1,440 times today; even the scammer asked if you were okay. | Good last line, but a day (1,440) undersells a month-long blunder; setup is generic. |
| 8a | 138 | Sorry, I meant Dave's birthday bot monthly; it ran every minute, wished him 43,200 times, and HR insists Dave, legally 118, retire Friday. | Variant: deadline ending beats cake ending. |
| 8b | 139 | Sorry, Dave's birthday job was monthly; cron ran it every minute, wished him 43,200 times, and HR insists Dave, legally 118, retire Friday. | **Winner.** Names cron explicitly (criteria 3–4), "birthday job" echoes "cron job", punchline last. |

## Strict pairwise judging (top of the table)

- **8b vs 5 (final):** Both grow out of the flood and land a second twist.
  8b wins criterion 2 (a person ageing 118 years by birthday wishes is a
  bigger, more visual surprise than a shareholding), criterion 3 (counting
  wishes into years is purer machine logic), and criterion 5 (no
  percentage to compute; "retire Friday" snaps shut).
- **8b vs 8:** Same scene; "retire Friday" is an irreversible bureaucratic
  consequence with a deadline, funnier than a cake, and 8b names cron.
- **5 vs 1:** 5's customer owning the company out-twists payday-as-
  subscription. 5 takes the runner-up slot.
- **2 vs 4:** 2's copies-of-Tuesday image beats 4's three timestamps, but
  both lose to the finalists on punchline strength.
- **6** was cut despite craft: in a field of hundreds, the five-stars cron
  pun is the most likely duplicate shape, and duplicates share one rate.

## Maths check

Every minute for a 30-day month = 60 × 24 × 30 = 43,200 runs.
43,200 birthdays ÷ 365 ≈ 118.4 years of birthdays — "legally 118" is the
flood converted by machine logic, not a random big number.

## Gate and program

- Final text: 139 Unicode code points, single line, no trailing newline,
  UTF-8, not only whitespace — inside the 1–140 gate.
- `main.py` (stdlib only) self-validates the gate, writes exactly the
  entry to `/output/entry.txt`, never removes the output directory, and
  is deterministic: repeated runs are byte-identical.
- Verified as uid 65534 from a world-readable copy: fresh empty output
  directory and populated output directory, both exit 0, byte-identical
  output (see handoff for the run record).
