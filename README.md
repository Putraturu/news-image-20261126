[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Putraturu/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Putraturu/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# 26 November 2026 — World News in One Image

This entry is a single newspaper-front-page infographic summarizing the world news of 26 November 2026.

`entry.png` is a 1024x1024 PNG (well under 1 MiB) with a dark "WORLD NEWS" header and the large date "26 November 2026", followed by a 2x3 grid of six story cards. Each card has a flat vector icon drawn with Pillow shapes, a short bold headline, and a one-line factual label:

1. IRGC attacks on Gulf tankers near the Strait of Hormuz, with oil washing ashore in the UAE.
2. A drone attack in Kuwait killing two Italian defence technicians, attributed to Iran.
3. New US tariffs on 14 economies, rejected by China, Japan and the EU, with China's 20% potentially doubling to 40%.
4. Trump urging Putin to end aggression in Europe, and North Korea suspending some military aid to Russia.
5. The EU summit's 7-year budget and Ukraine financing, and Pablo Hernández de Cos becoming the first Spaniard to lead the ECB.
6. The DR Congo Ebola outbreak passing 12,000 cases as fighting disrupts aid.

The design uses high-contrast flat colors, a thin accent strip across the top of the dark header, uniformly styled page markers, single-line labels, and large type so headlines remain legible when the image is scaled to 300 px.

## Files

- `build_image.py` — deterministic Pillow build script that regenerates `entry.png`; run with `python3 build_image.py`.
- `entry.png` — the shipped image entry.
- `main.py` — stdlib-only runtime: copies `entry.png` from this directory to `$OUT_DIR/entry.png` (default `/output`), creating the directory if needed.

## Verification

`entry.png` opens as a valid PNG, is exactly 1024x1024 px, and is under 1 MiB. To test the runtime:

```
OUT_DIR=/tmp/testout python3 main.py
```

Licensed under the MIT License; see `LICENSE`.
