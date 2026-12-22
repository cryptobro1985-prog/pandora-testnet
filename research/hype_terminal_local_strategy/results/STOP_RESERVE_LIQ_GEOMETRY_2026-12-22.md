# Stop reserve / liquidation geometry — 2026-12-22
Research only. Original reports read directly: D250 71 signals, 67 finalized, original fixed cut 22/67 vs diagnostic 33/75; original periods exclude June. Do not equate cohorts. Original 1% cut or closer structural stop, no tight trail. No new replay claimed.

Analytical scenario: risk / (0.01 + 0.004 + gap); 0.004 is assumed round-trip costs including stress. Loss at 3% gap = exposure * 0.044. Isolated 25x approximate distance = 1/25 - 0.0067 (current indicative maintenance rate, not historical; excludes fee, tier, funding and mark basis). Not a liquidation engine. At 3% gap stop distance 4% exceeds approximate 3.33% liquidation distance; reducing notional alone does not fix isolated leverage geometry. No promotion.

```json
[
  {
    "risk": 0.0025,
    "gap": 0.0025,
    "exposure": 0.15151515151515152,
    "lossAt3pctGap": 0.006666666666666666,
    "isolated25xApproxDistance": 0.0333,
    "stressDistance": 0.0125
  },
  {
    "risk": 0.0025,
    "gap": 0.01,
    "exposure": 0.10416666666666667,
    "lossAt3pctGap": 0.004583333333333333,
    "isolated25xApproxDistance": 0.0333,
    "stressDistance": 0.02
  },
  {
    "risk": 0.0025,
    "gap": 0.03,
    "exposure": 0.05681818181818182,
    "lossAt3pctGap": 0.0025,
    "isolated25xApproxDistance": 0.0333,
    "stressDistance": 0.04
  },
  {
    "risk": 0.005,
    "gap": 0.0025,
    "exposure": 0.30303030303030304,
    "lossAt3pctGap": 0.013333333333333332,
    "isolated25xApproxDistance": 0.0333,
    "stressDistance": 0.0125
  },
  {
    "risk": 0.005,
    "gap": 0.01,
    "exposure": 0.20833333333333334,
    "lossAt3pctGap": 0.009166666666666667,
    "isolated25xApproxDistance": 0.0333,
    "stressDistance": 0.02
  },
  {
    "risk": 0.005,
    "gap": 0.03,
    "exposure": 0.11363636363636365,
    "lossAt3pctGap": 0.005,
    "isolated25xApproxDistance": 0.0333,
    "stressDistance": 0.04
  }
]
```
Reproduce with formulas above. Source for indicative MMR: https://dexgc.com/en/perp/hype/bybit (2026-12-22). Missing matched trade paths, historical margin tiers and mark prices; no forward or MTM claim.
