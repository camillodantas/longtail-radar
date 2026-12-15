# Edit-submission text — LongTail Radar v2 (paste before 20:59 BRT 15 Dec 2026)

## Pitch / What it does
LongTail Radar — live market intelligence for Solana's long tail, not another price table. It scans 100 Solana-ecosystem markets live from the CoinGecko API and scores every token with outlier-proof percentile math (35% liquidity turnover, 25% directional 24h momentum, 15% 1h acceleration, 15% market-cap depth, 10% 7d trend, minus a volatility-risk penalty for extreme moves on thin turnover). A market-regime engine reads breadth, median momentum and long-tail vs majors relative strength and names the regime. Every token carries an explained signal — Breakout attention, Quiet accumulation, Momentum building, Overheated — risk, Capitulation watch — with plain-language reasons, so traders see attention forming and know why it fired. Includes 1h/24h/7d changes, 7-day sparklines, watchlist, CSV shortlist export, and an onchain layer of Solana DEX trending/new pools with liquidity and thin-liquidity risk flags. Stablecoins, wrapped assets and zero-market-cap listings are excluded. Live: https://radar.camillodantas.com · Repo: https://github.com/camillodantas/longtail-radar

## Role of the CoinGecko API
Core data source across three surfaces: (1) GET /coins/markets?category=solana-ecosystem with sparkline=true and price_change_percentage=1h,24h,7d through a server-side Cloudflare Pages Function proxy (Analyst key as Pages secret, Pro API, key never reaches browser/repo); (2) CoinGecko onchain DEX data via GeckoTerminal for Solana trending/new pools (liquidity reserve, volume, transactions, pool age); (3) resilience chain proxy → direct CoinGecko → real snapshot, so the product never renders empty under rate limits.

## How it uses Solana
The scanned universe is the Solana ecosystem category; the onchain layer is Solana DEX pools; and the header strip reads live Solana mainnet state (absolute slot, epoch, TPS) from a public Solana JSON-RPC endpoint every 30 seconds, so market attention is read against current onchain network activity.

## Anything else
Demo video shows the v1 walkthrough; the live product has since shipped v2 (percentile score, regime engine, explained signals, onchain pools) — please judge the live URL. Not financial advice; risk flags are a feature, not a disclaimer afterthought.


Update v3: token dossier with 7-day history chart, percentile breakdown, risk grade and data coverage; global CoinGecko context (/global + trending); decision log that reprices every saved call; security headers; mobile-first layout. Positioning: LongTail Radar — Solana market-regime engine & position sizer. Read the regime, then size the long tail.
