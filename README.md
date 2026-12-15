# LongTail Radar

**Live discovery for Solana markets beyond the crowded top 100 — every token
scored on liquidity turnover, momentum and market-cap depth.**

Live app: https://radar.camillodantas.com
Built during the CoinGecko × Superteam **Long Tail** hackathon (1–15 Dec 2026).
Not financial advice.

## What it does

Scans the Solana-ecosystem category (100 markets by volume) live from the
CoinGecko API and scores every token:

- **45% liquidity turnover** — 24h volume / market cap
- **35% 24h momentum** — absolute 24h price change
- **20% market-cap depth** — log10(market cap)

Each component is min–max normalised across the scanned set; the score is
0–100. Search, a long-tail filter (rank > 100), a micro-cap filter
(< $50M) and five sort modes (score, volume, momentum, turnover, market cap)
turn the long tail into a focused research shortlist. Stablecoins are
excluded from the ranking.

## How CoinGecko API is used

- Core data source: `GET /coins/markets?category=solana-ecosystem`
  (`order=volume_desc`, `per_page=100`, `price_change_percentage=24h`),
  called through a server-side Cloudflare Pages Function proxy
  (`functions/api/markets.js`).
- With `COINGECKO_API_KEY` set as a Pages secret, the proxy calls the Pro
  API (`pro-api.coingecko.com`, `x-cg-pro-api-key` header) — the Analyst
  plan claimed for the hackathon. Without it, the public API is used.
- The key is never committed and never reaches the browser. CoinGecko is
  attributed in the UI wherever its data is shown.

## How Solana is used

- The entire scanned universe is the Solana ecosystem category; the product
  is a discovery and research surface for Solana long-tail tokens.
- The header strip reads **live Solana mainnet state** — absolute slot,
  epoch and transactions per second — from a public Solana JSON-RPC
  endpoint (`getEpochInfo`, `getRecentPerformanceSamples`), refreshed every
  30 seconds, so market attention is read against current onchain network
  activity. It is fail-silent: the market UI never depends on it.

## Setup (run it yourself)

No build step and no dependencies — static HTML plus one Pages Function.

1. Clone this repo.
2. Optional: copy `.env.example` values into your host's secret store.
   On Cloudflare Pages: project → Settings → Environment variables →
   add `COINGECKO_API_KEY` (Production). Never commit a real key.
3. Deploy with Cloudflare Pages, output directory `public/`, with
   `functions/` at the project root:

   ```bash
   npx wrangler pages deploy public
   ```

4. Open the deployed URL. Without a key it still works on the public
   CoinGecko API (lower rate limits).

## Screenshots

Screenshots of the live app (full table, long-tail filter, micro-cap filter,
score formula) are in `docs/` in the submission repo.

## Team

Camillo Dantas — X: @dantascamillo
