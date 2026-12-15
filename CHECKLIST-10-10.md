# LongTail Radar — checklist vs listing (15 Dec 2026, ~17:40 BRT)

## Requisitos do listing
- [x] Live app: https://radar.camillodantas.com (HTTP 200, v2 verificada em produção)
- [x] Repo público: https://github.com/camillodantas/longtail-radar (commits cd12c039, 633380f9)
- [~] Demo video ≤3min: demo.mp4 84s existe; campo Demo da submissão está com mirror — trocar pelo link do vídeo na edição (link temporário expira 17/12; ideal YouTube/Loom/X)
- [x] README setup + .env.example sem chave real
- [x] README "How CoinGecko API is used" + "How Solana is used"
- [x] Screenshots 2–4: 3 data cards SVG no README (dados reais 15/12)
- [x] Atribuição CoinGecko onde dado é mostrado (UI + README)
- [x] CoinGecko core: markets multi-timeframe+sparkline, onchain pools GeckoTerminal
- [x] Solana meaningful: universo Solana + pools DEX Solana + mainnet slot/epoch/TPS ao vivo
- [x] Sem chave commitada; sem resultado fabricado; um projeto, uma track
- [x] Construído no hackathon (1–15/12)

## Critérios dos juízes
- Usefulness: regime + sinais explicados + sizer + watchlist/CSV — uso semanal real
- CoinGecko data at work: 3 superfícies (markets, onchain, fallback resiliente)
- Execution: end-to-end, README roda, app nunca vazio (proxy→direto→snapshot)
- Solana integration: categoria + pools onchain + RPC mainnet
- Design/demo: UX clara; demo v1, produto v2 (declarado no texto de edição)
- Lente da track (números certos, risco visível): percentil anti-outlier, penalidade de risco, flags thin-liquidity, sizer com teto de liquidez

## Gaps honestos (não inflar)
- Analyst key não configurada como secret (proxy público + fallback cobrem; Pro automático se Camillo adicionar)
- Demo field precisa troca pelo vídeo na edição da submissão antes 20:59 BRT
- Sem wallet connect/programa Solana (não exigido; onchain data satisfaz)
- Vitória NÃO garantida: 741 submissões, 5 prêmios na track, julgamento 22/12

## v3 judge-expectation upgrade (15 Dec ~17:40 BRT)
- [x] Token dossier on click: score percentile breakdown bars, risk grade, ATH distance, FDV, circulating %, 7d realised volatility + max drawdown from sparkline, exit-liquidity (1% mcap in days of volume)
- [x] Global context strip: CoinGecko /global (mcap, BTC/ETH dominance) + /search/trending, fail-silent
- [x] CSV enriched with risk grade, ATH distance, FDV

## v4 daily workspace + UX (15 Dec ~17:45 BRT)
- [x] Daily brief 60s, presets (quiet/breakout/micro/watchlist), price+score alerts w/ browser notifications, compare up to 3, manual holdings P/L, workspace JSON export, share-link filters — all local, no account/wallet
- [x] Logo SVG (radar sweep + long-tail curve), favicon, OG tags, top nav, footer, hover/focus/reduced-motion/print, mobile sticky controls
- [x] Business model stated in-product: free habit loop → Pro sync/alert delivery/API, never signals
- Market read: DexScreener/Birdeye own raw DEX tables+alerts; CoinGecko/Birdeye own data; nobody leads with regime + explained signals + decision accountability for Solana long tail — that is the wedge.

## Final pass (~17:43 BRT)
- [x] CRITICAL FIX: /api/markets in production was returning HTML (direct-upload deploy had dropped the Pages Function). Restored as advanced-mode worker public/_worker.js; verified JSON + x-data-source/x-coingecko-plan headers on radar.camillodantas.com, home HTTP 200.
- [x] v4 pushed to GitHub repo (was v3).
- [x] Final submission text consolidated in EDIT-SUBMISSION-TEXT.md.
- Honest gaps: Analyst key not a Pages secret yet (public plan + snapshot fallback; Pro auto-activates with secret); demo link temporary (expires 17/12); victory not guaranteed (~749 submissions, judging 22/12); received R$ 0.

## v5 borrowed-strategies pass (~17:50 BRT)
- [x] Researched real CoinGecko API users: exchanges/wallets discovery+metadata (Coinbase/MetaMask/Phantom), engagement (Kraken), compliance/tax/treasury auditable pricing, AI agents anti-hallucination
- [x] Implemented live, fail-silent: /coins/categories sector rotation (>$100M, noise-filtered), /derivatives/exchanges leverage weather (OI concentration), /global/decentralized_finance_defi DeFi dominance, /exchange_rates BRL lens (SOL in reais, USD/BRL)
- [x] Showcase updated five → nine surfaces; JS syntax validated

## v6 responsive + user complaints + CoinGecko sweep (~17:58 BRT)
- [x] Hamburger menu ≤760px (aria-expanded/controls, Escape, outside-click, resize close); nav links no longer vanish on mobile
- [x] Responsive QA screenshots 320/360/390/430 (docs/qa-mobile.png = 390); stats/signals/controls/tables contained, touch ≥48px, 16px inputs (no iOS zoom), landscape sticky off
- [x] Real user complaints researched: DexScreener alert in pool-token terms removed (Play review 18 Nov 2026), clear-all-alerts missing, PnL panel requested — implemented SOL-pair + BRL alerts via /exchange_rates and one-click clear triggered/all
- [x] CoinGecko sweep (site/API status/social): Solana Wallet Tracking announced 14/12 → read-only wallet tracker implemented (public RPC + CoinGecko SOL price, no connection/signature); Fear & Greed from /global; wallet PnL/megafilter/holders are Analyst-gated (401 keyless, verified) — activate with secret
- [x] Deployed via wrangler (worker compiled, deployment 5d8549a6), production verified: burger/pair-terms/wallet/Fear&Greed present, /api/markets 200 JSON

## v7 deep pass (~18:05 BRT)
- [x] Unmet-request research: exit simulator (realizable value 25/50/100%, impact, days-to-exit), organic-attention/wash plausibility flag, transparent pre-buy risk checklist (unverified items labeled), what-changed-since-last-visit diff, beta/correlation vs SOL, dilution FDV/mcap warning
- [x] New CoinGecko surfaces live-tested 200 keyless: /coins/{id}/tickers (where-to-trade, trust, venue spread), /coins/{id}/market_chart 30d, /coins/{id} categories/community/developer, /derivatives SOL funding weather — twelve surfaces total
- [x] Mobile app-first: bottom app nav (Brief/Scan/Exit/Wallet/Beyond), safe-area insets, 52px targets, PWA manifest, standalone display
- [x] Bug fixes: attention-arbitrage duplicate append on refresh, CSV name quoting, keyboard "/" search
- [x] Deployed direct-upload WITH _worker.js attached (deployment b1873bc6); production verified home 200 v7 markers, /api/markets JSON worker alive, manifest 200. Lesson: deploy.py alone drops worker — attach _worker.js part.

## Compilado final (~18:10 BRT)
- [x] 28 pedidos do Camillo compilados e verificados item a item: COMPILADO-PEDIDOS-CAMILLO.md
- [x] Polimento: scroll-margin âncoras, respiro bottom-nav mobile, FAQ alvo 44px, manifest branco/azul identidade
