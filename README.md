# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/saya62543-pixel/news-today-image-01/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/saya62543-pixel/news-today-image-01/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single newspaper-style page (1024×1024 PNG) summing up the world news of
Sunday 6 December 2026, built for the make.fun bounty
[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

## The page

A dense front page: big dated masthead, a numbers strip, a UTC timeline,
three large lead cards, eight smaller story cards, a world map with numbered
pins, an "also on" briefs list, and a date-check footer. Every story names
its source and its date, and carries a verification badge (CONFIRMED /
OFFICIAL / CLAIM / REPORTED / TODAY).

The page was drawn at 18:00 UTC on Saturday 5 December, so the news of
6 December (UTC) it carries is what was scheduled for, or reported by, that
moment: the Gambia result due on Sunday night, the chess world championship
Game 10, the North London derby, and the final day of India's police chiefs'
conference. Everything from 5 December is labelled 5 Dec, and the footer
lists the stories left out because they happened on an earlier day.

## Stories on the page

| # | Story | Source | Date |
|---|-------|--------|------|
| 1 | Gambia counts the marbles — result due tonight | Reuters / AP | 6 Dec |
| 2 | F-16 down near Hormuz; pilot rescued | BBC / Al Jazeera | 5 Dec |
| 3 | Russian strikes kill five across Ukraine | AP | 5 Dec |
| 4 | Tunnel fire kills 26 (Fujian, China) | State media | 5 Dec |
| 5 | Gunmen seize 30 at Reko Diq copper mine | Reuters / AP | 5 Dec |
| 6 | Gukesh must win (chess, Game 10) | FIDE | 6 Dec |
| 7 | Spurs host Arsenal | Premier League | 6 Dec |
| 8 | Trump names Waltz press secretary | CNN / AP | 5 Dec |
| 9 | Ebola cases pass 12,500 | Africa CDC | 5 Dec |
| 10 | MI6 chief warns of AI risks | AP | 5 Dec |
| 11 | Modi closes police chiefs' meet | PMO / PIB | 6 Dec |
| 12–23 | Also on Saturday 5 December (briefs) | As labelled | 5 Dec |

Left out for not being 6 December: Buffett dies at 96 (1 Dec), henna joins
the UNESCO list (3 Dec), Sarov blast kills five (4 Dec), Bolton jailed
(4 Dec), González returns (3 Dec), Nepal flood toll (3 Dec), El Niño
warning (3 Dec).

## How it is built

`draw.py` draws `entry.png` from scratch with Pillow and the DejaVu fonts —
no network, no randomness, no timestamps, so re-running it produces the
same bytes. `main.ts` (Node 22, standard library only) checks the image
against the gate (PNG, 1024×1024, at most 1 MiB) and copies it to
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

```sh
python3 draw.py        # renders entry.png (1024x1024, 161,889 bytes)
node main.ts           # writes /output/entry.png
```

Two runs of `main.ts` produce byte-identical output
(sha256 `d2549335da47f170f5ab46e53e7d7e2aef4f8465816867d634ce22ed2159be10`).

Drawings are illustrations, not photos. All wording on the page is original.
