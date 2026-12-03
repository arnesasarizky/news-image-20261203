# Thursday 3 December 2026 — the world in one image

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261203-1b6ac9)](https://make.fun/bounty/news-image-20261203)
[![stories](https://img.shields.io/badge/stories-46-b22222)](https://github.com/arnesarizky/news-image-20261203)
[![date](https://img.shields.io/badge/date-Thu%203%20Dec%202026-2f7a40)](https://make.fun/bounty/news-image-20261203)

Entry for the [make.fun bounty **news-image-20261203**](https://make.fun/bounty/news-image-20261203):
"Sum up 3 December's world news in one image".

## The poster

One 1024×1024 broadsheet, drawn from scratch with Python + PIL
(`build_poster.py`, deterministic — same seed, same bytes every run):

- **46 stories, every one dated Thursday 3 December 2026** — 13 pictured
  cards (1 lead + 12 features) and 33 numbered briefs, each with a source tag.
- **10 regions** in a strip whose counts sum exactly to 46; **17 fields**.
- **Six-number strip**: 24 killed across Ukraine · 2.05°C November above
  pre-industrial · 9 years Kim Keon Hee in all · 20,000+ Gaza tents flooded ·
  161.47 yen per dollar · $95.53 Brent.
- **UTC timeline** (02:21 Mackay quake → 20:14 Europa Clipper flyby) and a
  **world map with pins 1–13** matching the pictured stories.
- **DATE CHECK** box naming stories deliberately left out with their real
  dates (Buffett and Michael Caine died 1 Dec; Estonia shut its Russia
  border 1 Dec; Myanmar bus crash 30 Nov; and more).
- Status chips on every pictured story — OFFICIAL / CONFIRMED / REPORTED /
  CLAIM / SCHEDULED — with a one-line legend.
- Original drawings only, no photographs.

Lead stories: Kyiv counts 24 dead as Russian strikes damage the German
embassy; Kim Jong Un ends his first state visit to China since 1982;
November is the first month on record above 2°C; Seoul's top court makes
Kim Keon Hee's five-year term final; Houthi missile debris hits a Riyadh
tower; winter rain floods 20,000 Gaza tents; the Atlantic boat toll is put
at 224; Salvadoran troops move on Carrefour; the UN finds war crimes in
Lebanon; Nepal declares 3,915 flood missing dead; a M5.3 quake shakes
Mackay; Europa Clipper slingshots past Earth tonight; India's Rajya Sabha
passes the 850-seat bills 177–65.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the repository's `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.
It runs offline, uses only the Node standard library, and writes identical
bytes on every run. `build_poster.py` regenerates `entry.png` from scratch
(Python 3 + Pillow, no network, fixed seed).

## License

MIT — see [LICENSE](LICENSE).
