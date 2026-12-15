# LongTail Radar

**Live discovery for Solana markets beyond the crowded top 100 — every token
scored on liquidity turnover, momentum and market-cap depth, inside a named
market regime, with exit and risk visible before entry.**

- **Live app:** https://radar.camillodantas.com
- **Demo (66 seconds, real screen recording with narration and captions):** https://radar.camillodantas.com/demo.mp4 — also
  embedded in the in-app Judge tour
- Built during the CoinGecko × Superteam **Long Tail** hackathon
  (1–15 Dec 2026), Trading & Financial Markets track.
- Not financial advice. Numbers right, risk visible — that is the product.

![Desktop — regime, scan and signals](https://radar.camillodantas.com/screenshots/desktop.png)
![Mobile app-first — light-blue identity](https://radar.camillodantas.com/screenshots/mobile.png)
![Scan — ranked tokens with sparklines and explained signals](https://radar.camillodantas.com/screenshots/demo.png)

Real screenshots of the live app (desktop 1440px, mobile 390px), hosted on
the product domain so they always show the shipped build.

## What it does

DexScreener and Birdeye win raw DEX tables; CoinGecko wins verified
aggregated data. Neither answers the professional question: *given the
regime, my book and exit liquidity, what deserves capital — and what would
prove me wrong?* LongTail Radar is that decision layer for the Solana long
tail.

It reads the 100 largest Solana-ecosystem markets by volume live from the
CoinGecko API, excludes stablecoins and wrapped/bridged assets, and scores
every remaining token with **outlier-proof percentile math**: each factor
becomes a percentile rank inside the scanned set, so one +300% outlier
cannot crush every other token to zero.

- **35% liquidity turnover** percentile — 24h volume / market cap
- **25% directional 24h momentum** percentile
- **15% 1h acceleration** percentile
- **15% market-cap depth** percentile — log10(market cap)
- **10% 7d trend** percentile
- minus a **volatility-risk penalty** for extreme moves on thin turnover

## Features

**Decide**

- **Market-regime engine** — breadth, median momentum and long-tail vs
  majors relative strength, named (Risk-on expansion, Long-tail rotation,
  Flight to majors, Risk-off/defensive, Selective). Signals are read inside
  the regime, not against a fantasy bull market.
- **Explained signals** per token — Breakout attention, Quiet accumulation,
  Momentum building, Overheated — risk, Capitulation watch — each with
  plain-language reasons, 1h/24h/7d changes and 7-day sparklines.
- **Token dossier** on click: percentile score breakdown, risk grade, data
  coverage, ATH distance, FDV, circulating supply, realised 7-day
  volatility, max drawdown, exit liquidity, 30-day history, where-to-trade
  venues with trust scores and spread, categories, community and developer
  data, beta/correlation vs SOL, and a transparent pre-buy risk checklist
  (unverified items labelled, never faked).
- **Position sizer** bound by both risk budget and a 2%-of-24h-volume
  liquidity ceiling — the app says which constraint binds.
- **Exit simulator** — realizable value at 25/50/100% exit with price
  impact and days-to-exit. Screen value is not exit value.
- **Attention arbitrage** — trending search crossed with tape confirmation:
  attention without turnover is hype; turnover without search is quiet
  accumulation.

**Run the day**

- **60-second daily brief** and **action queue**: triggered alerts, stressed
  holdings, watchlist movers, overheated names — or an honest "nothing
  needs you".
- **What changed since your last visit**, diffed locally in ten seconds.
- **Alerts** in USD, score, SOL pair terms and reais (R$) — with browser
  notifications and one-click clear of triggered/all.
- **Watchlist, compare up to 3 finalists, saved-screen presets, shareable
  filter links, CSV shortlist export.**
- **Private manual holdings** with live P/L and a **stress test** repricing
  the book under SOL −10/−20/−35% using each token's 7-day beta.
- **Decision log** that reprices every saved decision — wins and losses
  visible, no fabricated track record.
- **Future desk**: concentration HHI, weighted alpha vs SOL, liquidity
  runway at 2% of daily volume, and a copyable attributed daily brief.
- **Help center**: 29 searchable topics covering every feature, number and
  limit.

Everything personal lives only in your browser's local storage — no
account, no wallet connection. Workspace JSON export for backup.

**Beyond the scan** — strategies borrowed from real CoinGecko API users
(exchanges/wallets discovery, compliance/treasury auditable pricing,
AI-agent grounding), live and fail-silent: sector rotation, leverage
weather (derivatives open-interest concentration), SOL funding weather,
DeFi dominance, RWA markets, public-company treasury holdings, a BRL lens
(SOL and sizer numbers in reais), global context and Fear & Greed.

Business model: the free daily brief and alerts build the habit; Pro would
sell saved-screen sync, Telegram/Discord alert delivery and API access —
never signals, never guaranteed returns.

## How CoinGecko API is used

CoinGecko is the core data source — **seventeen surfaces** composed into
one workflow, read **live in real time**: the browser calls CoinGecko and
GeckoTerminal directly (per-visitor quota, spaced request queue, 55-second
in-memory cache), auto-refreshing every 60 seconds, with a server-side
Cloudflare Pages advanced-mode worker proxy (`public/_worker.js`, allowlist
+ 60-second edge cache of live payloads) as the second live route:

| Surface | Used for |
|---|---|
| `/coins/markets` (category `solana-ecosystem`) | The scan: 100 markets, 1h/24h/7d, sparklines |
| `/global` | Global context, Fear & Greed |
| `/search/trending` | Attention arbitrage |
| `/search` | Universal search for any asset the API knows |
| `/coins/categories` | Sector rotation |
| `/derivatives/exchanges` | Leverage weather (open interest) |
| `/derivatives` | SOL funding weather |
| `/global/decentralized_finance_defi` | DeFi dominance |
| `/exchange_rates` | BRL lens, alerts in reais |
| `/coins/{id}/tickers` | Where-to-trade, trust scores, spread |
| `/coins/{id}/market_chart` | 30-day history in the dossier |
| `/coins/{id}` | Categories, community, developer data |
| `/rwas/markets` | Real-world-asset markets |
| Public treasury endpoint | Public-company crypto holdings |
| `/ping` | API surface monitor |
| `/simple/supported_vs_currencies` | Currency coverage check |
| GeckoTerminal onchain pools | Solana DEX trending/new pools, liquidity flags |

An in-app **API surface monitor** pings the surfaces with live status and
latency for every surface, read live.

With `COINGECKO_API_KEY` set as a Pages secret, the proxy calls the Pro API
(`pro-api.coingecko.com`, `x-cg-pro-api-key` header). That secret is **not
currently configured** in production, so the live app runs on the public
API with real-time direct requests plus the edge-cached live proxy — the
front end only ever renders live data, shows the exact update time, and
every proxy response exposes its source and plan in headers. The key is never committed and never
reaches the browser.

Attribution follows the brand guide wherever data is shown:
**Data powered by [CoinGecko](https://www.coingecko.com?utm_source=longtail-radar&utm_medium=referral)**
and
**On-chain data powered by [GeckoTerminal](https://www.geckoterminal.com?utm_source=longtail-radar&utm_medium=referral)**.

Reference architecture for integrators: **discover** with `/search` +
`/coins/markets` · **contextualise** with `/global`, trending, categories,
derivatives, DeFi, RWA and treasury · **verify onchain** with GeckoTerminal
pools + Solana RPC · **decide** with regime, percentile score, sizer, exit
and stress · **account** with decision-log repricing. Cache shared
payloads, never expose the key, show data freshness and coverage —
unknown is not safe.

## How Solana is used

- The entire scanned universe is the Solana-ecosystem category; the product
  is a discovery and research surface for Solana long-tail tokens.
- **Onchain Solana DEX trending/new pools** via GeckoTerminal, with
  liquidity, volume, transactions, pool age and thin-liquidity risk flags.
- **Read-only wallet tracking**: paste a Solana address — SOL balance valued
  with CoinGecko prices, token balances, largest holdings. No wallet
  connection, no signatures, nothing stored.
- **Live Solana mainnet state** in the header — absolute slot, epoch and
  transactions per second from a public JSON-RPC endpoint
  (`getEpochInfo`, `getRecentPerformanceSamples`, with a fallback endpoint),
  refreshed every 30 seconds, fail-silent: the market UI never depends on
  it.

## Architecture

No build step, no dependencies — one static HTML file plus one
advanced-mode Pages worker:

```text
public/
  index.html            the whole app (UI, score, regime, help center)
  _worker.js            /api/* proxy: allowlist, 60s edge cache of live
                        payloads, security headers, server-side key
  snapshot.json         API-only reserve capture (never rendered in UI)
  manifest.webmanifest  PWA manifest (installable)
  sw.js                 network-first service worker (API never cached)
  demo.mp4              66s real screen recording, narrated with captions, permanent on-domain
  screenshots/          README screenshots of the shipped build
.env.example            configuration template (no real keys, ever)
```

Resilience by design: request timeouts on client and upstream so no panel
can hang, a spaced live-request queue with a 55-second in-memory cache so
panels never hammer the API, corrupt/legacy local storage can never blank
the app, the tab auto-refreshes live data every 60 seconds while visible,
broken token images hide
themselves, and API-sourced names are sanitised against XSS.

Mobile app-first: bottom app navigation, hamburger menu, safe-area insets,
≥44px touch targets, 16px inputs (no iOS zoom), 100% responsive from
320px to desktop, visible focus, reduced-motion support, print styles.

## Setup (run it yourself)

1. Clone this repo.
2. Optional: copy `.env.example` values into your host's secret store.
   On Cloudflare Pages: project → Settings → Environment variables → add
   `COINGECKO_API_KEY` (Production). Never commit a real key.
3. Run locally — the advanced-mode worker in `public/_worker.js` serves
   `/api/*`, so no separate functions directory is needed:

   ```bash
   npx wrangler pages dev public
   ```

   Or deploy to Cloudflare Pages with output directory `public/`:

   ```bash
   npx wrangler pages deploy public
   ```

4. Open the deployed URL. Without a key it still works on the public
   CoinGecko API with real-time data refreshed every 60 seconds.

## Team

Camillo Dantas — X: [@dantascamillo](https://x.com/dantascamillo)

## Disclaimer

LongTail Radar is a research and risk-visibility tool, not financial
advice and not a signal service. Scores, signals and simulations are
estimates from public market data; always verify on the actual pool or
exchange before trading.
