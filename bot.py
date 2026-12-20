"""trend-ticker-bot: match trending keywords to DexScreener tokens.

Early version. Keywords are hardcoded; X and TikTok sources come later.
"""

import requests

# Filter limits (USD). Change these to suit you.
MIN_LIQUIDITY = 10_000
MIN_FDV = 50_000
MIN_MARKET_CAP = 50_000

DEXSCREENER_SEARCH = "https://api.dexscreener.com/latest/dex/search"


def get_trending_keywords():
    """Placeholder. Replace with real X / TikTok sources."""
    return ["pepe", "doge"]


def search_tokens(keyword):
    """Search DexScreener for pairs matching a keyword."""
    resp = requests.get(DEXSCREENER_SEARCH, params={"q": keyword}, timeout=15)
    resp.raise_for_status()
    return resp.json().get("pairs") or []


def passes_filters(pair):
    liquidity = (pair.get("liquidity") or {}).get("usd") or 0
    fdv = pair.get("fdv") or 0
    market_cap = pair.get("marketCap") or 0
    return (
        liquidity >= MIN_LIQUIDITY
        and fdv >= MIN_FDV
        and market_cap >= MIN_MARKET_CAP
    )


def main():
    for keyword in get_trending_keywords():
        try:
            pairs = search_tokens(keyword)
        except requests.RequestException as err:
            print(f"[{keyword}] search failed: {err}")
            continue

        hits = [p for p in pairs if passes_filters(p)]
        print(f"\n[{keyword}] {len(hits)} of {len(pairs)} pairs passed the filters")

        for p in hits[:5]:
            token = p.get("baseToken", {})
            liquidity = (p.get("liquidity") or {}).get("usd")
            print(
                f"  {token.get('symbol')} on {p.get('chainId')} | "
                f"liq ${liquidity:,.0f} | mcap ${p.get('marketCap', 0):,.0f} | "
                f"{p.get('url')}"
            )


if __name__ == "__main__":
    main()
