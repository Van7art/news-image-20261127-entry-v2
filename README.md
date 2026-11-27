# The World — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Van7art/news-image-20261127-entry-v2/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Van7art/news-image-20261127-entry-v2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-image summary of the world's news on Friday 27 November 2026, drawn as a classic newspaper front page — **"THE WORLD"**.

The lead story is EU leaders ending their Brussels summit deadlocked over a near €1.6 trillion budget for 2028–2034 and a €45bn loan for Ukraine in 2027. Around it, 12 more stories cover the day's biggest headlines, plus a footer noting the chess title's rest day after three draws and a Cairo tanker blaze that killed 31. Every story was verified against reporting in the 27 November 2026 news cycle; the dated source list is in [NOTES.md](NOTES.md).

## How it was made

`gen.py` renders the image deterministically with Python and Pillow — no network, no clock, no randomness — and refuses to write an image if any line of text would overflow its box. The chosen variant is the broadsheet (`vA/`); `vB/` (poster grid) and `vC/` (globe poster) are the alternates.

## Run it

```sh
python3 main.py
```

This copies `entry.png` to `output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` if set) and verifies the copy byte-for-byte with SHA-256, checking the image is a 1024×1024 PNG under 1 MiB.

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=4e96xqxt&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
