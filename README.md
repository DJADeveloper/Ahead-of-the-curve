# ahead-of-the-curve

One small AI experiment a day, built with Claude Code from that morning's Daily AI dose and, when there is one, a repo or Hugging Face Space to remix.

## How a day works

1. **Learn (15 min):** watch or listen to the Daily AI dose.
2. **Build (30 to 45 min):** in this repo, run
   `/experiment <paste the mini project> <optional repo or Space link>`
   Claude Code makes a dated folder under `experiments/`, writes the README and a failing test, and builds until "Done when" passes or time runs out.
3. **Log (5 min):** run `/log` to add today's entry to [LOG.md](LOG.md).

## Rules

- Public sample data only. Nothing from GeoPoint or CAIR, ever.
- Every experiment ends with a number: a score, a count, cost or tokens.
- Small beats complete. Miss a day, skip it.

## Layout

```
CLAUDE.md                 how Claude works in this repo
LOG.md                    one entry per day, newest first
.claude/skills/           /experiment and /log
templates/python/         starter copied into each experiment
data/samples/             public sample data
experiments/YYYY-MM-DD-slug/
```
