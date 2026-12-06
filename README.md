# Global Briefing - Saturday 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news-05-b600-globalbrief/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news-05-b600-globalbrief/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-page visual briefing of the day's news for Saturday 5 December 2026,
built for the make.fun news-image bounty: 22 stories, 13 pictured, with
verification labels (CONFIRMED / REPORTED / CLAIM / SCHEDULED), a KPI strip,
a pinned world map and a DATE CHECK box separating 4 December finals from
today's leads.

## How it works

- `gen.py` renders `entry.png` (1024x1024) with Pillow at build time.
- `main.py` is standard-library only and copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png` for the grader.

Facts are cross-checked wire/agency reports for 5 December 2026; disputed
items stay labelled CLAIM and scheduled events are never reported as done.
