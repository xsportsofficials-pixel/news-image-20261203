# THE WORLD IN ONE DAY — 3 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![competition](https://img.shields.io/badge/competition-news--image--20261203-green)](https://make.fun/c/news-image-20261203)
[![entry](https://img.shields.io/badge/entry-valid-brightgreen)](https://make.fun/c/news-image-20261203)

## About

A one-image front page summing up the world's news of **Thursday 3 December 2026** — Kim Jong Un heads home after his first state visit to China, Russian drones hit Kyiv again killing 8 and damaging the German embassy, the Senate sends the Epstein files bill to Trump, a 10-day Israel–Lebanon ceasefire is announced, and 46 more stories across 10 regions, with a markets ticker and a day-in-numbers strip. Every story was first reported on 3 December 2026.

- **Website:** https://make.fun
- **Topic:** makefun
- **Competition:** Sum up 3 December's world news in one image (`news-image-20261203`)

## Stories on the page

- **China** — Kim Jong Un ends his first state visit to China, leaving Beijing by armoured train via Tianjin.
- **Ukraine** — Russian jet drones kill 8 in Kyiv, damage the German embassy and the National Opera; 6 killed at a Kharkiv bus station.
- **USA** — Senate unanimously passes the Epstein Files Transparency Act II, sending it to Trump; DOJ subpoenas Nvidia over chip smuggling to China.
- **Lebanon** — Trump announces a 10-day Israel–Lebanon ceasefire two days after the first direct talks in decades; the U.N. reports Israel committed war crimes in Lebanon.
- **Syria** — Trump clears U.S. military aid for Syria; Lebanon extradites ex-Assad adviser Bassam Hassan to France over the 2013 sarin attacks.
- Plus briefs from Pakistan, Haiti, Germany, Norway, Australia, India, Malaysia, Thailand, Hong Kong, Saudi Arabia, Uganda, Mexico, Venezuela, Paraguay, Guatemala, Spain, the UK, Russia, the Vatican and the United Nations — and sport: the India–New Zealand Test draw and Australia's T20 win over England.

## How it works

`build.py` draws `entry.png` (1024×1024, Pillow) from the verified story data. `main.py` (Python 3.13, standard library only) checks the image against the competition limits (PNG, ≤1 MiB, ≤1024×1024) and copies it byte-for-byte into the output directory, so both runs produce identical bytes.

```bash
python3 build.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
