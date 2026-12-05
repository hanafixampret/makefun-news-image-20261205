# The World in One Picture — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/hanafixampret/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/hanafixampret/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page that sums up Saturday 5 December 2026's world news in
one 1024×1024 image: Bitcoin crashes below $50,000 for the first time since
2024, Cuba condemns an airspace violation, a grenade attack wounds three
soldiers in Lebanon, India's central bank hikes its rate to 6%, Kim Jong Un
ends his first state visit to China, plus chess and El Niño — with a footer
strip of three more stories of the day.

## How it works

`entry.png` is the image. `main.py` (Python 3.13, standard library only)
copies it to `/output/entry.png`; both grader runs therefore write identical
bytes. No network is used.

## Sources

Headlines verified against reporting published on 5 December 2026 by the
Wall Street Journal, BBC, Al Jazeera, Reuters and The Hindu.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (127,430 bytes, 1024x1024 PNG)
```

## License

MIT — see [LICENSE](LICENSE).
