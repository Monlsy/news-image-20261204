# The World in One Page — 4 December 2026

Entry for the [make.fun](https://make.fun) competition
**`news-image-20261204`** — *Sum up 4 December's world news in one image*.
Prize $100, shared by the top 50 entries. Entry deadline 2026-12-06T00:00:00Z.

## The image

A newspaper front page, **1024×1024 PNG, 247,631 bytes**, drawn fresh for this
competition. The masthead names the day — **Friday 4 December 2026** — and the
page carries eight verified stories from that day's news cycle:

1. **Kyiv, Ukraine** — Russian drone hits the Oasis shopping mall in Obolon:
   four killed, a dozen hurt; third straight day of daytime strikes; Kyiv marks
   4 December a day of mourning.
2. **Strait of Hormuz** — Trump says the US is "not looking" for a deal with Iran;
   Iran threatens to block Gulf oil exports while the US blockade of its ports lasts.
3. **Washington** — Senate grills Nvidia chief Jensen Huang over chips smuggled
   to China; panel votes to subpoena Commerce Secretary Lutnick.
4. **New Delhi** — Rajya Sabha passes delimitation and women's reservation bills,
   177–65; a third of seats to be reserved for women.
5. **Dhaka** — Ex-PM Sheikh Hasina postpones her planned 16 December return home.
6. **Ankara** — Magnitude 5.5 earthquake hits Çorum province, felt in Ankara; no deaths.
7. **Oslo** — Norway's Labour Party denies Nobel Peace Prize chair Jørgen Watne
   Frydnes a second term, a first in 125 years.
8. **Africa / Chess** — UAE quits the Sudan Quad; UN appeals for $2.8bn for the
   Horn of Africa; Gukesh draws game seven of the World Chess Championship.

Sources: AP, Reuters, Al Jazeera, USA Today, CNN, BBC, The Economic Times.
Every fact was checked against at least two independent reports.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the bundled
`entry.png` to `/output/entry.png` and verifies its size, dimensions and
sha256 first, so two runs write byte-identical output:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — entrypoint
- `entry.png` — the front-page image (1024×1024, 247,631 bytes)
- `frontpage.html` — the page source the image was rendered from
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim

Payout wallet: `AXw8pKd2FyaBSQbjSrcdVjXGdEzHRPUStzta4ubcxf2M`
