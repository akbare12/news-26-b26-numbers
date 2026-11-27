# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b26-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b26-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 16 regions, drawn as a one-day newspaper front page.

## Layout V24

- Masthead + a two-line **DATE CHECK** (stories deliberately left out
  because they happened on other days: COP31 failed 22 Nov, Shenzhou-24
  launched 25 Nov, the Cairo tanker blast 25 Nov, and more).
- Left 60%: an **ALSO IN THE NEWS** block of 37 more stories in three
  columns, above a world map with numbered pins at the real story
  locations.
- Right 40%: three stacked heroes — the Macy's 100th Thanksgiving Parade
  postponed by the storm, the IRGC's Hormuz tanker-mine claim, and the
  global market rebound on Trump's tariff salvo — above a 5×2 grid of
  ten more stories.
- A thin timeline strip and a sources footer close the page. The map
  pins sit at the real story locations; where two pins are close (Gaza
  and Jerusalem, Washington for both the tariff story and SpaceX) the
  pins are nudged apart with leader lines back to the true points.

Every hero, card and ALSO item carries a literal tag: `[C]` confirmed,
`[R]` reported, `[CL]` claim. The Macy's postponement is `[C]`, the IRGC
Hormuz claim is `[CL]`, the tariff rebound is `[C]`.

## How it is built

`gen.py` (Pillow) draws `entry.png` at build time: every string is
measured with PIL font metrics and asserted to fit its real column
width — nothing is silently truncated. Art scenes are drawn on layers
exactly the size of their own boxes and pasted in, so art never covers
a headline or a stat. `main.py` is standard-library only and copies
`entry.png` to `MAKEFUN_OUTPUT_DIR`.

## Verification

- `entry.png`: 1024×1024 px, 205759 bytes, under the 1 MiB cap.
- SHA-256: `bceec55dc04ed649063fd1d4f38f82c130c71b8f313f455f163f14c6548aa2d1`
- Stories: 50 (3 heroes + 10 cards + 37 ALSO), regions: 16.
- Each hero carries a full "WHY IT MATTERS:" sentence above its stat
  bar, and each hero, card and ALSO item carries a literal `[C]` / `[R]` /
  `[CL]` tag.
- Stdlib-venv simulation: `main.py` runs with no Pillow installed and
  its output SHA-256 matches `entry.png`.

## License

MIT — see `LICENSE`.
