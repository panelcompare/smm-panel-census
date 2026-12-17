# World census of SMM panels

<!-- head:start -->
**3,819 SMM panels were working on 2026-12-17**, out of 46,285 domains read. Another 1,044 had closed, moved or been switched off.
<!-- head:end -->

An **SMM panel** is a wholesale site that sells followers, likes, views and comments through an order form or an API.
This repository is an open register of the ones found on the public web: one row per site, with the market it sells to,
the software it runs on, the size of its price list and how its prices compare with the rest of the world.

The live version, with a page for every panel and every country, is at
**[panelcompare.com/census](https://panelcompare.com/census)**. Licence: **CC BY 4.0**.

## How many SMM panels are there in each country?

<!-- countries:start -->
| Market | Live panels | Share of 1,746 |
|---|---:|---:|
| India | 423 | 24.2% |
| Turkey | 216 | 12.4% |
| Brazil | 144 | 8.2% |
| Bangladesh | 132 | 7.6% |
| South Korea | 97 | 5.6% |
| Indonesia | 96 | 5.5% |
| Pakistan | 76 | 4.4% |
| Russia | 68 | 3.9% |
| Egypt | 63 | 3.6% |
| Nigeria | 61 | 3.5% |
| United Kingdom | 46 | 2.6% |
| Vietnam | 44 | 2.5% |
<!-- countries:end -->

The market is the country a panel sells to, read from its own pages (currency, phone code, domain ending, language,
what it calls itself). It is not where the owner is. About half of all panels give no hint and are left blank, and
`market_confidence` says how strong the signs were.

## What software do SMM panels run on?

<!-- software:start -->
| Software | Live panels | Share of 3,151 |
|---|---:|---:|
| Perfect Panel | 2,591 | 82.2% |
| Own software | 193 | 6.1% |
| SmartPanel | 110 | 3.5% |
| Socpanel | 84 | 2.7% |
| My Rental Panel | 70 | 2.2% |
| WordPress | 29 | 0.9% |
| ExcelPanel | 27 | 0.9% |
| Official Rental Panel | 20 | 0.6% |
<!-- software:end -->

Many panels that look like separate companies are rented storefronts on the same software.

## Files

| Path | What it holds |
|---|---|
| `data/panel-census.csv` | The register: one row per live site, including shops that sell followers by the package (`kind` = `store`) |
| `data/totals.json` | The counts behind the tables: countries, software, currencies, payment methods, platforms, missing policies |
| `snapshots/YYYY-MM-DD.csv` | A frozen copy of the register on that day |
| `scripts/update.py` | Rebuilds all of the above from panelcompare.com |
| `examples/quickstart.py` | Reads the register and prints a few answers |

## Main columns

| Column | Meaning |
|---|---|
| `footprint_rank` | Order by web footprint: popularity, linking domains, age, catalogue size. **Not a quality or trust ranking** |
| `kind` | `panel`, `likely` (most signs of a panel, not all) or `store` |
| `market`, `market_confidence` | Country the site sells to, and how strong the signs were |
| `software` | Panel software identified from the files the site serves |
| `services_listed` | Services on its public price list, when that list is open |
| `price_vs_world_median` | 0.5 means about half the going rate; needs at least eight services in common |
| `platforms`, `payment_methods`, `languages` | Read from public pages, separated by `\|` |
| `linking_domains`, `tranco_rank` | Web footprint inputs |
| `policies` | Which of terms, refund and privacy pages the site links |
| `checked_at` | Day the site was last read |

Blank means *not found*, never *absent*.

## Method and limits

- Candidate domains come from the Common Crawl web graph, certificate transparency logs, public web scans, search
  results, hosting companies' address ranges and submissions.
- Each site's own pages are read for the marks of a panel: a services list priced per 1,000, accounts with a balance,
  an order API, known panel software. A site needs several.
- The reader names itself, obeys robots.txt and does not solve bot checks. Panels behind a bot check, or that live only
  inside a messaging app, are not in the count, so the true number is higher.
- A listing here is not a recommendation. Many services sold on these sites break the rules of the platforms they target.

PanelCompare is a commercial comparison site for SMM panels. It sells advertising and has ties with some panels in the
register. No payment or partnership is an input to this data.

## Cite

> PanelCompare, "World census of SMM panels", https://panelcompare.com/census (CC BY 4.0), with the day you read it.

## Related

- [What fake followers, likes and views cost](https://panelcompare.com/research/fake-engagement-prices): asking prices, refill promises and shared price lists
- [smm-panel-price-index](https://github.com/panelcompare/smm-panel-price-index): daily price per 1,000 for 180+ services
- [panelcompare-mcp](https://github.com/panelcompare/panelcompare-mcp): the same data for AI assistants
