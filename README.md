# LongTail Radar

**Live discovery for Solana markets beyond the crowded top 100 — every token
scored on liquidity turnover, momentum and market-cap depth.**

Live app: https://radar.camillodantas.com
Built during the CoinGecko × Superteam **Long Tail** hackathon (1–15 Dec 2026).
Not financial advice.

## What it does

Scans the Solana-ecosystem category (100 markets by volume) live from the
CoinGecko API, excludes stablecoins and wrapped/bridged assets, and scores
every remaining token with **outlier-proof percentile math**
(v2): each factor becomes a percentile rank inside the scanned set, so one
+300% outlier cannot crush every other token to zero.

- **35% liquidity turnover** percentile — 24h volume / market cap
- **25% directional 24h momentum** percentile
- **15% 1h acceleration** percentile
- **15% market-cap depth** percentile — log10(market cap)
- **10% 7d trend** percentile
- minus a **volatility-risk penalty** for extreme moves on thin turnover

On top of the score: a **market-regime engine** (breadth, median momentum,
long-tail vs majors relative strength), **explained signals** per token
(Breakout attention, Quiet accumulation, Momentum building, Overheated —
risk, Capitulation watch) with plain-language reasons, 1h/24h/7d changes,
7-day sparklines, a watchlist, CSV shortlist export, and an **onchain layer**
of Solana DEX trending/new pools (CoinGecko onchain data via GeckoTerminal)
with liquidity and thin-liquidity risk flags. Clicking any token opens a **token dossier**: percentile score breakdown, risk grade, ATH distance, FDV, circulating supply, 7-day realised volatility and max drawdown computed from the sparkline, and exit liquidity. A global-context strip adds CoinGecko `/global` and `/search/trending` so the Solana regime is read against the global tape. Stablecoins, wrapped assets
and zero-market-cap listings are excluded from the ranking.

## How CoinGecko API is used

- Core data source: `GET /coins/markets?category=solana-ecosystem`
  (`order=volume_desc`, `per_page=100`, `sparkline=true`,
  `price_change_percentage=1h,24h,7d`), plus onchain Solana DEX pools
  (`/networks/solana/trending_pools`, `/new_pools` via GeckoTerminal),
  called through a server-side Cloudflare Pages advanced-mode worker
  proxy (`public/_worker.js`).
- With `COINGECKO_API_KEY` set as a Pages secret, the proxy calls the Pro
  API (`pro-api.coingecko.com`, `x-cg-pro-api-key` header) — only if that secret is configured — it is not currently configured in
  production, so the live app runs on the public API. Without it, the
  public API is used.
- Borrowed strategies from real API users (exchanges/wallets discovery,
  compliance/treasury auditable pricing, AI-agent grounding), implemented
  live and fail-silent: `/coins/categories` sector rotation,
  `/derivatives/exchanges` leverage weather (open-interest concentration),
  `/global/decentralized_finance_defi` DeFi dominance, and
  `/exchange_rates` BRL lens (SOL and sizer numbers in reais),
  `/coins/{id}/tickers` where-to-trade with trust scores and venue spread,
  `/coins/{id}/market_chart` 30-day history, `/coins/{id}` categories /
  community / developer data, and `/derivatives` SOL funding weather —
  seventeen CoinGecko surfaces in one product.
- Unmet user requests shipped: exit simulator (realizable value at
  25/50/100% exit, price impact, days-to-exit), what-changed-since-last-
  visit diff, beta/correlation vs SOL, transparent pre-buy risk checklist
  (organic-volume plausibility, dilution; unverified items labeled, never
  faked). Mobile app-first: bottom app navigation, safe-area insets, PWA
  manifest, 100% responsive with hamburger menu.
- The key is never committed and never reaches the browser. Attribution follows the brand guide in the UI wherever data is shown:
  **Data powered by [CoinGecko](https://www.coingecko.com?utm_source=longtail-radar&utm_medium=referral)**
  and **On-chain data powered by [GeckoTerminal](https://www.geckoterminal.com?utm_source=longtail-radar&utm_medium=referral)**.

## How Solana is used

- The entire scanned universe is the Solana ecosystem category; the product
  is a discovery and research surface for Solana long-tail tokens.
- Onchain Solana DEX trending/new pools via GeckoTerminal, and read-only
  Solana wallet tracking (paste an address: SOL balance valued with
  CoinGecko prices, token balances — no wallet connection, no signatures).
- The header strip reads **live Solana mainnet state** — absolute slot,
  epoch and transactions per second — from a public Solana JSON-RPC
  endpoint (`getEpochInfo`, `getRecentPerformanceSamples`), refreshed every
  30 seconds, so market attention is read against current onchain network
  activity. It is fail-silent: the market UI never depends on it.

## Setup (run it yourself)

No build step and no dependencies — static HTML plus one advanced-mode Pages worker (`public/_worker.js`).

1. Clone this repo.
2. Optional: copy `.env.example` values into your host's secret store.
   On Cloudflare Pages: project → Settings → Environment variables →
   add `COINGECKO_API_KEY` (Production). Never commit a real key.
3. Run locally (the advanced-mode worker in `public/_worker.js` serves
   `/api/*`, so no separate functions directory is needed):

   ```bash
   npx wrangler pages dev public
   ```

   Or deploy to Cloudflare Pages with output directory `public/`:

   ```bash
   npx wrangler pages deploy public
   ```

4. Open the deployed URL. Without a key it still works on the public
   CoinGecko API (lower rate limits).

## Screenshots

![Desktop — regime, scan and signals](https://radar.camillodantas.com/screenshots/desktop.png)
![Mobile app-first — light-blue identity](https://radar.camillodantas.com/screenshots/mobile.png)
![Scan — ranked tokens with sparklines and explained signals](https://radar.camillodantas.com/screenshots/demo.png)

Real screenshots of the live app (desktop 1440px, mobile 390px), hosted on
the product domain so they always show the shipped build. Live app:
https://radar.camillodantas.com

## Team

Camillo Dantas — X: @dantascamillo

## Daily workspace (v4)

A 60-second morning routine, all local — no account, no wallet: daily
brief, saved-screen presets, price/score alerts with browser
notifications, compare up to 3 finalists, private manual holdings with
live P/L, workspace JSON export and shareable filter links. Business
model: free brief + alerts build the habit; Pro would sell saved-screen
sync, Telegram/Discord alert delivery and API access — never signals,
never guaranteed returns. Production serves `/api/markets` through an
advanced-mode Pages worker (`public/_worker.js`): live CoinGecko first, real snapshot
fallback under rate limits, plan/source exposed in response headers.

## Command center (v8)
Action queue, holdings stress test, universal CoinGecko search, API surface monitor — seventeen CoinGecko surfaces in one product.

## v9 — Future desk
Concentration HHI, weighted alpha vs SOL (7d), liquidity runway at 2% of daily volume, copyable attributed brief, and reference architecture for CoinGecko integrators. Market read: DexScreener/Birdeye own raw DEX tables, CoinGecko owns verified aggregated data; LongTail Radar is the decision layer — regime, sizing, exit, stress and accountability.

## Footer menu (final)
Footer navigation with a prominent Back to top plus Brief/Scan/Exit/Wallet/Help, 48px touch targets, full-width on mobile — no overlap with the bottom app navigation.

## Demo
84-second walkthrough, hosted permanently on the product domain (no expiring
link): https://radar.camillodantas.com/demo.mp4 — also embedded in the
in-app Judge tour. Live app: https://radar.camillodantas.com

## Predictive hardening (final, pre-deadline)
Failure-mode pass for judging day: snapshot fallback is labelled with its
exact capture date and age (never presented as current), demo is permanent
on-domain, every client and upstream request has a timeout so no panel can
hang, Solana RPC has a fallback endpoint, corrupt/legacy localStorage can
never blank the app, fallback responses are negative-cached 60s so repeated
clicks cannot hammer a rate-limited upstream, the tab auto-refreshes every
5 minutes while visible, and a network-first service worker makes the PWA
installable with an offline shell (API responses are never SW-cached).

## Final general review (pre-judging)
Whole-system pass as a first-time judge: production endpoints verified live
(app, `/api/markets`, demo, screenshots, manifest, service worker), no
duplicate IDs or broken anchors, no secrets in browser or repo, canonical
URL set, valid link markup in the Judge tour, and the demo/poster/screenshots
served from the product domain so a cloned repo still shows them. The repo
contains only the product (README, `.env.example`, `public/`) — internal
process notes were removed so nothing stale contradicts the shipped build.
