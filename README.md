[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/yudidarmansyah46/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/yudidarmansyah46/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# THE WORLD TODAY — Thursday 3 December 2026

One image that sums up the world's news of Thursday 3 December 2026, drawn as a
newspaper front page. Entry for the [make.fun bounty
news-image-20261203](https://make.fun/bounty/news-image-20261203).

![THE WORLD TODAY, 3 December 2026](entry.png)

## The day's stories

- **Lead — Peace talks, no breakthrough.** After five hours with President Putin in
  Moscow, President Trump's envoys Steve Witkoff and Jared Kushner left the Kremlin
  with no breakthrough, Moscow confirmed on Wednesday. Trilateral
  Russia–Ukraine–US talks resumed in Abu Dhabi for a second day.
- **Kyiv under fire.** Russian drones struck the capital on Wednesday, killing at
  least eight people in Kyiv and 19 across Ukraine; the German embassy was damaged
  and cars burned near the National Opera, a day after the British ambassador's
  residence was hit.
- **Kim meets Xi in Beijing.** Xi Jinping said "important" agreements were reached
  with Kim Jong Un at Zhongnanhai to deepen ties — Kim's first state visit to China,
  and the first by a North Korean leader in 44 years.
- **UN: war crimes in Lebanon.** UN rights chief Volker Türk's report (published
  Tuesday) finds reasonable grounds that Israel committed war crimes in Lebanon,
  and possibly crimes against humanity; Hezbollah attacks on Israeli civilians
  also amount to war crimes. At least 3,798 killed in Lebanon, March–June.
- **Epstein files bill goes to Trump.** The Senate passed the Epstein Files
  Transparency Act by unanimous consent on Wednesday, a day after the House voted
  419–4.
- **India votes to redraw its map.** The Lok Sabha passed delimitation 363–166,
  lifting the House ceiling from 550 seats to 850, with a 33% women's quota.
- **Markets & sport.** The yen broke 160 to the dollar, its weakest since July.
  Arsenal 1–1 Brentford; India–NZ 2nd Test drawn.

## How it runs

`draw.py` (Pillow, build time only) draws the front page into `entry.png`
(1024×1024 PNG). `main.py` is the shipped entry point: standard library only,
it validates the image (PNG magic, ≤ 1 MiB) and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). It runs with no network
and writes identical bytes on every run.

```sh
python3 draw.py            # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
