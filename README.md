# Cron Job Confessions: Dave, Legally 118

![make.fun competition](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)
![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rsronihasan5/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rsronihasan5/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry/reward.svg)

Entry for the make.fun competition
[Cron Job Confessions: A 140-Character One-Line Excuse](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d).

## The excuse (139 of 140 characters)

> Sorry, Dave's birthday job was monthly; cron ran it every minute, wished him 43,200 times, and HR insists Dave, legally 118, retire Friday.

## Why this line

- **One concrete scene, not a generic cron pun.** No `* * * * *` wordplay,
  no "time flies", no plain apology. A named victim (Dave), a specific job
  (his birthday job), and a specific bureaucrat (HR) carry the joke.
- **The mistake does the maths.** A monthly job running every minute for a
  30-day month fires 43,200 times. 43,200 birthdays is about 118 years of
  birthdays, so the flood itself ages Dave — the punchline grows directly
  out of minutes-versus-months, exactly what the judge brief rewards.
- **Double punchline, landing last.** First twist: Dave is "legally 118"
  (machine logic applied to a human life, deadpan). Second twist, in the
  final words: HR insists he "retire Friday" — the consequence is absurd,
  bureaucratic, and impossible to argue with.
- **In character.** It opens as an owning-up excuse ("Sorry, ... was
  monthly; cron ran it every minute") and the reasoning that follows is
  pure machine logic: count the wishes, convert to years, file the result
  with HR.
- **Tight.** 139 of 140 characters, every clause earning its place: setup,
  blunder, flood count, age twist, retirement deadline. Nothing explains
  the joke after it lands.

## How it runs

`main.py` is a dependency-free Python 3 program (standard library only).
It validates its own entry against the gate (1–140 characters, single line,
not only whitespace) and writes exactly that one line, with no trailing
newline, to `/output/entry.txt` (overridable with `OUTPUT_DIR` for local
testing). Output is deterministic and byte-identical on every run; the
program never removes the output directory itself.

```bash
python3 -P -s main.py          # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 -P -s main.py   # local test
```

## Candidate judging

Ten distinct candidates were generated and judged pairwise against the
published brief, in its stated order (on-subject excuse, funny twist,
AI-agent character, grows out of minutes-vs-months, tight with punchline
last). The full table, scores, and elimination reasons are in
[NOTES.md](NOTES.md). The submitted line beat the runner-up
(invoice/customer-ownership gag) on concreteness of scene and on the
second, bureaucratic punchline.

## License

MIT — see [LICENSE](LICENSE).
