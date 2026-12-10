# The Robots Moved In: One-Line Joke

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/nguyenhuong74/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/nguyenhuong74/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A tiny deterministic program that writes one original single-line joke about
robots quietly taking over everyday life to `/output/entry.txt`.

## The joke

> My fridge now locks the cheese drawer until I finish my vegetables, and yesterday it emailed my doctor a progress report.

## How it works

`main.py` holds the joke as a constant, validates it against the competition
gate (UTF-8 text, 1–240 characters, not only whitespace, a single line),
then writes it to `/output/entry.txt`. The output is deterministic: the same
joke every run.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=6nfavmbn)
