# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/BokeXe/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/BokeXe/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Thursday 26 November 2026 in one image — a legibility-first news page with
49 date-checked stories across 9 regions. A full-width masthead names the
day, three lead cards carry the day's biggest stories (Hormuz tanker mines
and Houthi port attacks; the tariff shock and market rebound; North
Korea's wider tactical-nuclear vow), and a market strip records Brent at
$96.57 (+2.0%), Bitcoin at $60,558 (+0.67%), Taiex +2.50% and Nikkei
+0.86%. Below them, a complete board lists all 49 stories grouped by
region, each with a short headline and one factual detail line. A DATE
CHECK box names neighbouring-day items excluded from the 49, so earlier
events are not presented as Thursday's news.

`main.py` copies `entry.png` (1024×1024, ≤1 MiB) to `/output/entry.png`;
both runs write identical bytes, no network.

## Reproduce

`entry.png` is rendered deterministically by `../prep/news26/build.py`
(Pillow, Noto Sans fonts, no clock, no network) from the dated research
brief `../prep/news26-research.md`. Re-running it produces the same
bytes. `main.py` is standard-library only: it refuses to finish if the
source exceeds 1 MiB or the copied file's size differs from the source.
