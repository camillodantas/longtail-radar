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
