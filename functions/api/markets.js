// Server-side CoinGecko proxy. Uses the Pro/Analyst API when
// COINGECKO_API_KEY is configured as a Pages secret; otherwise the
// public API. The key never reaches the browser.
export async function onRequestGet(context) {
  const key = context.env.COINGECKO_API_KEY;
  const path = "/coins/markets?vs_currency=usd&category=solana-ecosystem" +
    "&order=volume_desc&per_page=100&page=1&sparkline=false" +
    "&price_change_percentage=24h";
  const url = key
    ? "https://pro-api.coingecko.com/api/v3" + path
    : "https://api.coingecko.com/api/v3" + path;
  const headers = { accept: "application/json", "user-agent": "LongTailRadar/1.0 (+https://radar.camillodantas.com)" };
  if (key) headers["x-cg-pro-api-key"] = key;
  const res = await fetch(url, { headers, cf: { cacheTtl: 60, cacheEverything: true } });
  const body = await res.text();
  return new Response(body, {
    status: res.status,
    headers: {
      "content-type": "application/json",
      "cache-control": "public, max-age=60",
      "x-coingecko-plan": key ? "analyst-pro" : "public",
    },
  });
}
