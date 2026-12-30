#!/usr/bin/env python3
"""Steady Options Desk - steady paper-trading bot for predicted.gg make.fun week race.
Strategy: small long-premium Deribit crypto options only (24/7), tiny size per order. One small market order per run, spread across the race
window by cron, every race order tagged mf1.<commit8>.<n>. Tiny sizing
(~0.2% of equity or less) keeps drawdown minimal under MPPM(gamma=10),
which penalises large swings and requires beating the cash floor.
Paper only; no real money moves. API key comes from the environment and
is never committed.
"""
import json, os, time, urllib.request, urllib.error

API = os.environ.get("PREDICTED_API_URL", "https://api.predicted.gg")
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ["RACE_COMMIT8"]
ASSET_CLASS = os.environ.get("RACE_ASSET_CLASS", "option")
SYMBOLS = os.environ.get("RACE_SYMBOLS", "BTC_USDC-29JAN27-50000-C,ETH_USDC-29JAN27-1600-P").split(",")
QTY = os.environ.get("RACE_QTY", "0.01")
STATE = os.environ.get("STATE_PATH", "state.json")

def call(method, path, body=None):
    last = None
    for attempt in range(4):
        req = urllib.request.Request(API + path, method=method,
            data=json.dumps(body).encode() if body else None,
            headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            raise SystemExit(f"HTTP {e.code}: {detail}")
        except Exception as e:  # IncompleteRead / disconnects seen on this API; same client_order_id is idempotent
            last = e; time.sleep(3 * (attempt + 1))
    raise SystemExit(f"network error after retries: {last}")

def main():
    state = {"n": 0}
    if os.path.exists(STATE):
        state = json.load(open(STATE))
    if state["n"] >= 14:
        print("cap reached: 14 race orders already placed"); return
    n = state["n"] + 1
    order = {
        "client_order_id": f"mf1.{COMMIT8}.{n}",
        "symbol": SYMBOLS[(n - 1) % len(SYMBOLS)],
        "asset_class": ASSET_CLASS,
        "side": "buy",
        "qty": "0.1" if SYMBOLS[(n - 1) % len(SYMBOLS)].startswith("ETH") else QTY,
        "type": "market",
        "time_in_force": "gtc",
    }
    result = call("POST", "/v1/orders", order)
    print(json.dumps(result)[:800])
    state["n"] = n
    json.dump(state, open(STATE, "w"))

if __name__ == "__main__":
    main()
