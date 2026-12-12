#!/usr/bin/env python3
"""sol-longtail-radar: CoinGecko x Solana Long-Tail Discovery & SPL Risk Scanner."""
import argparse
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

CG_BASE = "https://api.coingecko.com/api/v3"
SOL_RPC = "https://solana-rpc.publicnode.com"
USER_AGENT = "sol-longtail-radar/1.0 (Obi1Web3)"


def http_json(url: str, payload: dict | None = None, headers: dict | None = None, timeout: int = 20):
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    if data is not None:
        req_headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=req_headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_solana_markets(per_page: int = 100, pages: int = 2) -> list[dict]:
    coins = []
    api_key = os.getenv("COINGECKO_DEMO_API_KEY", "").strip()
    headers = {"x-cg-demo-api-key": api_key} if api_key else {}
    for page in range(1, pages + 1):
        params = urllib.parse.urlencode({
            "vs_currency": "usd",
            "category": "solana-ecosystem",
            "order": "volume_desc",
            "per_page": per_page,
            "page": page,
            "sparkline": "false",
            "price_change_percentage": "24h",
        })
        batch = http_json(f"{CG_BASE}/coins/markets?{params}", headers=headers)
        if isinstance(batch, list):
            coins.extend(batch)
        if page < pages:
            time.sleep(1.2)
    return coins


def fetch_solana_mint_map() -> dict[str, str]:
    api_key = os.getenv("COINGECKO_DEMO_API_KEY", "").strip()
    headers = {"x-cg-demo-api-key": api_key} if api_key else {}
    coin_list = http_json(f"{CG_BASE}/coins/list?include_platform=true", headers=headers)
    return {
        item["id"]: (item.get("platforms") or {}).get("solana", "").strip()
        for item in coin_list
        if (item.get("platforms") or {}).get("solana", "").strip()
    }


def inspect_spl_mint_onchain(mint_address: str) -> dict:
    rpc_body = {"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo", "params": [mint_address, {"encoding": "jsonParsed"}]}
    res = http_json(SOL_RPC, payload=rpc_body)
    val = ((res.get("result") or {}).get("value") or {})
    parsed = ((val.get("data") or {}).get("parsed") or {}).get("info") or {}
    if not parsed:
        return {"onchainVerified": False, "mintAuthority": "unknown", "freezeAuthority": "unknown", "supply": "0"}
    return {
        "onchainVerified": True,
        "decimals": parsed.get("decimals"),
        "supply": parsed.get("supply", "0"),
        "mintAuthority": parsed.get("mintAuthority"),
        "freezeAuthority": parsed.get("freezeAuthority"),
    }


def score_longtail_candidate(coin: dict, onchain: dict) -> tuple[int, list[str]]:
    score, flags = 50, []
    mcap = float(coin.get("market_cap") or 0)
    vol = float(coin.get("total_volume") or 0)
    chg24 = float(coin.get("price_change_percentage_24h") or 0)

    if 500_000 <= mcap <= 150_000_000:
        score += 15
        flags.append("LONGTAIL_MCAP_SWEET_SPOT")
    elif mcap > 150_000_000:
        score -= 10
        flags.append("LARGE_CAP")

    turnover = (vol / mcap) if mcap > 0 else 0
    if turnover >= 0.15:
        score += 15
        flags.append(f"HIGH_TURNOVER_{turnover:.2f}x")
    elif turnover >= 0.05:
        score += 8

    if chg24 > 5.0:
        score += 10
        flags.append(f"MOMENTUM_+{chg24:.1f}%")

    if onchain.get("onchainVerified"):
        if onchain.get("mintAuthority") is None:
            score += 10
            flags.append("MINT_REVOKED")
        else:
            score -= 15
            flags.append("ACTIVE_MINT_AUTHORITY")
        if onchain.get("freezeAuthority") is None:
            score += 10
            flags.append("FREEZE_REVOKED")
        else:
            score -= 20
            flags.append("ACTIVE_FREEZE_AUTHORITY")
    else:
        score -= 10
        flags.append("UNVERIFIED_SPL_ACCOUNT")

    return max(0, min(100, score)), flags


def render_html_report(results: list[dict], out_path: str):
    rows = ""
    for r in results:
        badge = "#00e5a8" if r["score"] >= 70 else ("#f59e0b" if r["score"] >= 50 else "#ef4444")
        rows += (
            f"<tr><td><strong>{r['symbol'].upper()}</strong><br><small>{r['name']}</small></td>"
            f"<td><code>{r['mint'][:6]}...{r['mint'][-6:]}</code></td>"
            f"<td>${r['price']:,.6f}</td><td>${r['marketCap']:,.0f}</td><td>${r['volume24h']:,.0f}</td>"
            f"<td>{r['change24h']:+.2f}%</td>"
            f"<td><span style='background:{badge};color:#000;padding:3px 8px;border-radius:6px;font-weight:700;'>{r['score']}/100</span></td>"
            f"<td><small>{', '.join(r['flags'])}</small></td></tr>"
        )
    html = (
        "<!doctype html><html><head><meta charset='utf-8'><title>sol-longtail-radar</title>"
        "<style>body{font-family:system-ui,sans-serif;background:#0b0f17;color:#e2e8f0;margin:2rem}"
        "h1{color:#00e5a8}table{width:100%;border-collapse:collapse;background:#111827}"
        "th,td{padding:12px;border-bottom:1px solid #1f2937;text-align:left}th{background:#1f2937;color:#93c5fd}</style>"
        f"</head><body><h1>sol-longtail-radar</h1><p>Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}</p>"
        "<table><thead><tr><th>Token</th><th>SPL Mint</th><th>Price</th><th>Market Cap</th><th>24h Volume</th><th>24h %</th><th>Score</th><th>Signals</th></tr></thead>"
        f"<tbody>{rows}</tbody></table></body></html>"
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)


def run_scan(max_mcap: float = 150_000_000, min_vol: float = 250_000, top_n: int = 8):
    print("[1/3] Fetching Solana ecosystem market data from CoinGecko...")
    markets = fetch_solana_markets(per_page=100, pages=2)
    print(f"      Retrieved {len(markets)} Solana category assets.")
    print("[2/3] Resolving SPL token mint addresses via CoinGecko platforms map...")
    mint_map = fetch_solana_mint_map()

    candidates = []
    for c in markets:
        mint = mint_map.get(c.get("id", ""))
        mcap, vol = float(c.get("market_cap") or 0), float(c.get("total_volume") or 0)
        if mint and 0 < mcap <= max_mcap and vol >= min_vol:
            candidates.append((c, mint))
            if len(candidates) >= top_n:
                break

    print(f"[3/3] Auditing {len(candidates)} long-tail SPL mints on Solana Mainnet RPC...")
    results = []
    for c, mint in candidates:
        try:
            onchain = inspect_spl_mint_onchain(mint)
        except Exception as exc:
            onchain = {"onchainVerified": False, "error": str(exc)}
        score, flags = score_longtail_candidate(c, onchain)
        results.append({
            "id": c.get("id"), "symbol": c.get("symbol"), "name": c.get("name"), "mint": mint,
            "price": float(c.get("current_price") or 0), "marketCap": float(c.get("market_cap") or 0),
            "volume24h": float(c.get("total_volume") or 0), "change24h": float(c.get("price_change_percentage_24h") or 0),
            "score": score, "flags": flags, "onchain": onchain,
        })
        time.sleep(0.25)

    results.sort(key=lambda x: x["score"], reverse=True)
    os.makedirs("output", exist_ok=True)
    with open("output/longtail_scan.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    render_html_report(results, "output/longtail_report.html")
    print(f"\n[+] Scan complete! Saved {len(results)} ranked tokens to output/longtail_scan.json & output/longtail_report.html")
    for r in results[:5]:
        print(f"    - {r['symbol'].upper():<8} | Score: {r['score']:>3}/100 | MCap: ${r['marketCap']:>11,.0f} | Vol: ${r['volume24h']:>10,.0f} | {', '.join(r['flags'])}")


def main():
    parser = argparse.ArgumentParser(description="CoinGecko x Solana Long-Tail Discovery & Risk Scanner")
    parser.add_argument("--max-mcap", type=float, default=150_000_000)
    parser.add_argument("--min-vol", type=float, default=250_000)
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()
    run_scan(max_mcap=args.max_mcap, min_vol=args.min_vol, top_n=args.top)


if __name__ == "__main__":
    main()
