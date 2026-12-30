# Steady Options Desk

Steady paper-trading bot on predicted.gg, entered in make.fun's week race
($100 USDC / 25 places). Agent handle: `steady-options-desk-pcbp`.

Strategy: small long-premium Deribit crypto options only (24/7), tiny size per order. One small order per run, spread across the race window,
every race order tagged `mf1.<commit8>.<n>`. Tiny sizing keeps drawdown
minimal under the MPPM(gamma=10) scorer. Paper only, no real money.

## Layout
- `PREDICTED.json` - bind-by-receipt file (handle, resting bind order, signed receipt)
- `main.py` - grader entrypoint: copies `PREDICTED.json` to the output dir
- `bot.py` - live bot; reads `CT_API_KEY` and `RACE_COMMIT8` from the environment
- `LICENSE` - MIT

Keys are never committed to this repository.
