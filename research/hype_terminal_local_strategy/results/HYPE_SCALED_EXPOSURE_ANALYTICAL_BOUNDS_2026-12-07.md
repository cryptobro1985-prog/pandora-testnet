# Analytical exposure bounds — 2026-12-07
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. Not a replay.
For each original net equity return x at 5x exposure, scale by k = target risk / 0.0575. Assuming identical fills, proportional costs, no overlapping positions, and x > -1, concavity gives log(1+k*x) >= k*log(1+x). Thus each contiguous closed-trade interval has a scaled compound factor >= original factor**k. This yields a terminal lower bound and closed drawdown upper bound without inventing individual returns. Rounded source values imply approximate bounds. No mark-to-market, funding or gap stress inference. Monthly factors are separate interval lower bounds, not actual monthly equity. Six consecutive losses bounded by target risk only under original modeled maximum loss.
Inputs: equity [100,471.51,755.2,583.32,1037.06,1308.86], max closed DD 0.2936, max modeled loss 0.0575.
Results:
```json
[
  {
    "risk": 0.0025,
    "exposure": 0.2173913043478261,
    "k": 0.043478260869565216,
    "monthlyLowerFactors": [
      1.0697497985860056,
      1.0206912564659274,
      0.9888346829154709,
      1.0253333599245966,
      1.0101716765131987
    ],
    "finalLower": 111.8305790676164,
    "ddUpper": 0.014998285244609999,
    "streakLoss": 0.014906561914647898
  },
  {
    "risk": 0.005,
    "exposure": 0.4347826086956522,
    "k": 0.08695652173913043,
    "monthlyLowerFactors": [
      1.1443646315747993,
      1.0418106410259937,
      0.97779403013654,
      1.0513084989742627,
      1.0204468160294864
    ],
    "finalLower": 125.060784145984,
    "ddUpper": 0.02977162192894134,
    "streakLoss": 0.029627490643734378
  }
]
```
D250 unchanged; rejected overlays remain rejected. No production changes. No orders. Actual matched replay still required.
