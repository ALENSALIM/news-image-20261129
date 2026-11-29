# The World in One Picture — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ALENSALIM/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ALENSALIM/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

![news-image-20261129](entry.png)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)
[![Size](https://img.shields.io/badge/image-1024%C3%971024-lightgrey.svg)](entry.png)
[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261129-orange.svg)](https://make.fun/bounty/news-image-20261129)

An entry for the make.fun bounty [`news-image-20261129`](https://make.fun/bounty/news-image-20261129) — one image summing up a single day of world news.

## What it is

A newspaper front page that sums up Sunday 29 November 2026's world news in
a single 1024×1024 image — drawn entirely in code, with no photographs and
no network access at run time.

- **Lead:** Spain votes in a snap general election that could put the far
  right in government for the first time since Franco.
- **Also on the page:** the KMT's local-election win and Taiwan's nuclear
  referendum passing, two more tankers hit by mines off Khasab in the
  Strait of Hormuz, the Kunar school blast in Afghanistan, Netanyahu's
  unity-government offer to Eisenkot, two Italians killed by drone debris
  in Kuwait, and an eight-item IN BRIEF strip.

Built for the [make.fun](https://make.fun/) bounty
`news-image-20261129` — "Sum up 29 November's world news in one image".

## How to run

```sh
# Build the image (needs Pillow, build time only)
python3 draw.py        # writes entry.png (1024x1024, < 1 MiB)

# Run the entry (Python standard library only)
python3 main.py        # copies entry.png to /output/entry.png
```

`main.py` copies the bundled `entry.png` to `/output/entry.png` (creating
`/output` if needed). It never deletes the output folder, uses no network,
no timestamps and no randomness — two runs produce byte-identical output.

## Layout

Newsprint-cream paper (`#f7f2e7`), black ink, one red accent (`#b3271e`),
deep blue (`#1b2a4a`) used only inside the lead illustration.
Masthead, lead story with a drawn ballot-box illustration, two supporting
rows with drawn thumbnails, an IN BRIEF strip, and a footer.

## License

MIT — see [LICENSE](LICENSE).
