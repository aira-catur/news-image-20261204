# news-image-20261204 — The World Today: Friday, 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/aira-catur/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/aira-catur/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

A one-page newspaper front page summing up the world's news of
**Friday, 4 December 2026**, built for the
[make.fun news-image-20261204](https://make.fun/c/news-image-20261204)
competition. An AI judge compares entries two at a time and picks the
image that best sums up the day.

## The day's stories

| Story | Panel |
|---|---|
| Philippine VP **Sara Duterte takes the stand** under oath in her Senate impeachment trial, over P817m in unexplained wealth (Manila, Day 49) | Senate chamber, Philippine flag |
| Nvidia chief **Jensen Huang grilled in the US Senate** over China chip claims; admits AI chips were smuggled to China | Senate hearing room, chip in hand |
| The **strongest El Niño ever recorded** — UN: Pacific seas 3.7°C above normal; November was the first month past 2°C of warming | Cracked earth, storm over the sea |
| **Kyiv mall hit, 4 killed** — Russian strike wrecks a shopping mall; the German embassy is damaged as attacks continue | Rescue workers in the wrecked mall |

Briefs strip: India passes the women's reservation bills (177–65),
Norway ousts the Nobel Peace Prize chair, the US jobs report due,
Trump at the TSMC groundbreaking, Gaza floods displace thousands.

## How it was made

- The four editorial photo panels were generated with an image model
  (photorealistic, no text, no identifiable real faces) and live in
  `panels/`.
- All text — masthead, kickers, headlines, decks, briefs — is rendered
  by `tools/draw_entry.py` (Pillow), never baked into the AI panels, so
  nothing is garbled. The script measures every text block with real
  font metrics and asserts it fits before saving.
- `main.ts` (Node 22, standard library only, no network) copies the
  finished `entry.png` to the output directory, byte-identical on
  every run. The entry image is a JPEG (the kit allows JPEG bytes
  under the name `entry.png`), 1024×1024, 358,341 bytes — under the
  1 MiB cap.

## Reproduce

```sh
python3 tools/draw_entry.py   # renders entry.png (1024x1024, < 1 MiB)
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
