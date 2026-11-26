# The Day in the World — 25 November 2026

[![make.fun](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Kegelapan-ai/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Kegelapan-ai/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125)

An entry for the [make.fun bounty “Sum up 25 November's world news in one
image”](https://make.fun/bounty/news-image-20261125): one program that writes
one front page summing up Wednesday 25 November 2026.

## The image

`image.png` is a 1024×1024 newspaper front page, drawn with Pillow by
`build_image.py`. Six stories, all checked against live reporting from
25 November 2026:

1. **Trade (lead)** — The US proposes new tariffs on 14 major trading
   partners to fight excess factory capacity; China faces the highest
   rates, 20% more on top of earlier duties.
2. **Space** — Shenzhou-24 docks at China's Tiangong station carrying
   Pakistan's Muhammad Zeeshan Ali, the first foreigner ever to board it.
3. **Israel** — Judges in Jerusalem recommend prosecutors drop the most
   serious of three corruption cases against caretaker prime minister
   Benjamin Netanyahu.
4. **Egypt** — A fuel vehicle overturns and catches fire on the Cairo ring
   road: at least 30 killed, 25 injured, 27 vehicles burned.
5. **Poland** — Poland says it will soon create a no-fly zone near its
   Ukrainian border after airspace incursions it blames on Russia.
6. **Middle East** — The US tells citizens to leave Iran after attacks in
   Bahrain and Kuwait, and a Houthi strike on a Riyadh tower that wounded 11.

The footer ticker adds the Bangladesh garment wage rise (+36%, to 17,000
takas), dozens trapped in a flooded Indonesian gold mine, and leaked data
showing at least 490,334 Russian soldiers dead in Ukraine. Sources: Reuters,
Xinhua, Daily Summary, BBC. Any figure that could not be confirmed
against live reporting was left out.

## Run it

```sh
python3 build_image.py        # redraws image.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` copies the checked image into the output directory, so two runs
write byte-identical files. No network is used. Python 3.13, standard
library plus Pillow for the drawing step only.

## Licence

MIT — see [LICENSE](LICENSE).
