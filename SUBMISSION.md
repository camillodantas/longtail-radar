# LongTail Radar — submission pack (CoinGecko × Superteam Long Tail)

- Product (live): https://radar.camillodantas.com
- Mirror: https://longtail-radar-e3r.pages.dev
- Track: Trading & Financial Markets with CoinGecko Data
- Claim Analyst key by: 12 Dec 2026, 23:59 UTC (20:59 BRT) — form: https://tally.so/r/4arjxO (asks for Superteam Earn profile)
- Submit project by: 15 Dec 2026, 23:59 UTC via https://superteam.fun/earn/hackathon/long-tail

## Project name
LongTail Radar

## What it does
Live discovery for Solana-ecosystem markets outside the crowded top
ranks. Scans 100 markets by volume and scores each token on liquidity
turnover (45%), 24h momentum (35%) and market-cap depth (20%), with
search, long-tail/micro-cap filters and five sort modes.

## Role of the CoinGecko API
Core data source: `GET /coins/markets?category=solana-ecosystem`
through a server-side Cloudflare Pages Function. With the claimed
Analyst key configured as a Pages secret (`COINGECKO_API_KEY`), the
proxy calls the Pro API with `x-cg-pro-api-key`; the key never reaches
the browser or the repo.

## How it uses Solana
The scanned universe is the Solana ecosystem category; the product is
a discovery/research surface for Solana long-tail tokens and onchain
attention.

## Team
Camillo Dantas — X: @dantascamillo

## Still needed before final submission (15 Dec)
1. Claim Analyst key today (Tally form + Earn profile) and set it as
   Pages secret COINGECKO_API_KEY.
2. Public GitHub repo `camillodantas/longtail-radar` (integration
   cannot create repos: 403 — create manually, then push this folder).
3. Demo video ≤ 3 min: open radar.camillodantas.com, filter
   "Long tail only", sort by score, explain turnover/momentum/depth.

## Status check 15 Dec 2026 ~01:50 BRT (deadline today 20:59 BRT / 23:59 UTC)

- NOT submitted yet. No submission proof found in files/memory.
- Live app verified loading: https://radar.camillodantas.com (crawled 15/12 04:32 UTC).
- API proxy check returned HTTP 429 — possible public-API rate limit or
  Analyst key secret not set/exhausted on Cloudflare Pages. Verify
  `COINGECKO_API_KEY` Pages secret before submitting; key must stay only
  in the Pages secret store, never in repo/browser.
- Public repo `camillodantas/longtail-radar` does NOT exist (404).
  Creating it via GitHub integration retried 15/12 and failed again:
  `403 Resource not accessible by integration`. Repo must be created
  manually in browser (github.com/new, public, name longtail-radar),
  then files pushed (README.md, SUBMISSION.md, .env.example with empty
  value, .gitignore, functions/api/markets.js, public/index.html).
  Secret scan 15/12: no API key in any file; .env.example value empty.
- Demo video ≤3 min still missing.

## Exact remaining steps (browser, no spend)
1. github.com/new → public repo `longtail-radar` → upload the 6 files above.
2. Cloudflare Pages → project longtail-radar → Settings → Environment
   variables → confirm COINGECKO_API_KEY (Production) set; redeploy if added.
3. Record demo ≤3 min: open radar.camillodantas.com, "Long tail only"
   filter, sort by score, explain 45/35/20 formula + Solana slot strip.
4. superteam.fun/earn/hackathon/long-tail → submit in track
   "Trading & Financial Markets with CoinGecko Data" with texts above,
   live URL, repo URL, video link. Screenshot confirmation.

## Update 15 Dec 2026 ~15:00 BRT
- Public repo completed: https://github.com/camillodantas/longtail-radar (6 files, commit e0d4b5247e79c9b763eaa358915bcc59c1351f32). No key in repo; .env.example empty.
- Cloudflare Pages project longtail-radar: NO env vars set — COINGECKO_API_KEY secret is NOT configured (explains API 429 on public API). Key must be added by Camillo in Pages settings; never in repo/chat.
- Demo video created: demo.mp4, 84s, slides walkthrough.
- Remaining: Superteam Earn login (Turnstile blocked email route; try Google/other browser) and submit once in Trading & Financial Markets track with live URL, repo URL, demo link. Do not duplicate.

## Update 15 Dec 2026 ~16:45 BRT
- Anti-429 fallback deployed via wrangler (deployment 8350b093): /api/markets returns HTTP 200 with 100 markets; header x-data-source: snapshot-fallback while public API rate-limits Cloudflare egress. Live CoinGecko call still first; Analyst key secret, if added by Camillo, switches to Pro API automatically.
- App home HTTP 200 at https://radar.camillodantas.com.
- Remaining blocker: Superteam Earn login + one submission in Trading & Financial Markets track (live URL + repo + demo). Browser task required; Turnstile blocked email route earlier, try Google sign-in in Camillo session.

## Update 15 Dec 2026 17:07 BRT — SUBMITTED
- Superteam Earn submission received and confirmed by email 15/12/2026 17:07:49 BRT ("Submission Received!", track Trading & Financial Markets with CoinGecko Data). Winners announced by email after deadline; no date given. Submission is a chance, not received revenue (R$0 received).
- Live check 15/12 ~17:17 BRT: https://radar.camillodantas.com HTTP 200; /api/markets HTTP 200 with x-data-source: live (public plan), 100 markets.
- Do not duplicate submission. Edit window only until 15/12 20:59 BRT if a real defect is found.

## Update 15 Dec 2026 ~17:35 BRT — Radar v2 (edit-window upgrade)
- Robust percentile score (outlier-proof): 35% turnover + 25% directional 24h momentum + 15% 1h acceleration + 15% depth + 10% 7d trend, minus volatility-risk penalty. Stablecoins/wrapped/zero-mcap excluded.
- Market regime engine: breadth, median momentum, long-tail vs majors relative strength, named regime.
- Explained signals per token (Breakout attention / Quiet accumulation / Momentum building / Overheated — risk / Capitulation watch) with plain-language reasons; top signal cards.
- CoinGecko multi-timeframe (1h/24h/7d) + 7d sparklines; watchlist (localStorage); CSV shortlist export.
- Onchain layer: Solana DEX trending/new pools via CoinGecko onchain data (GeckoTerminal) with liquidity, volume, txns, pool age and thin-liquidity risk flags.
- Resilience: proxy -> direct CoinGecko -> real snapshot fallback chain; app never renders empty.
- Deployed to production (radar.camillodantas.com) and verified live. No victory promised; judging 22 Dec.
