# Stop-gap sizing audit — 2026-12-03
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05.
Analytical stress test only; no event replay. Frozen D250 and 1% adverse cut unchanged. Original round-trip cost 0.15%; additional gap scenarios are assumptions, not observed fills. For equity E, risk r, stop distance d=0.01, cost c=0.0015, adverse gap g, notional/E=r/(d+c+g). Margin/E at 25x = exposure/25. Funding and extra entry slippage not included; add adverse allowances before sizing. Actual gaps may exceed budget. Same formula for long and short using adverse fill distance relative to entry; short and long empirical gap distributions remain unknown.
Reproducible table (JSON, gap, then risk 0.25% and 0.5%): 
```json
[
  [
    0,
    {
      "exposure": 0.2173913043478261,
      "margin25": 0.008695652173913044,
      "lossIfSizedWithoutGap": 0.0025
    },
    {
      "exposure": 0.4347826086956522,
      "margin25": 0.017391304347826087,
      "lossIfSizedWithoutGap": 0.005
    }
  ],
  [
    0.001,
    {
      "exposure": 0.19999999999999998,
      "margin25": 0.008,
      "lossIfSizedWithoutGap": 0.0027173913043478264
    },
    {
      "exposure": 0.39999999999999997,
      "margin25": 0.016,
      "lossIfSizedWithoutGap": 0.005434782608695653
    }
  ],
  [
    0.003,
    {
      "exposure": 0.1724137931034483,
      "margin25": 0.006896551724137932,
      "lossIfSizedWithoutGap": 0.0031521739130434784
    },
    {
      "exposure": 0.3448275862068966,
      "margin25": 0.013793103448275864,
      "lossIfSizedWithoutGap": 0.006304347826086957
    }
  ],
  [
    0.01,
    {
      "exposure": 0.11627906976744187,
      "margin25": 0.004651162790697675,
      "lossIfSizedWithoutGap": 0.004673913043478261
    },
    {
      "exposure": 0.23255813953488375,
      "margin25": 0.00930232558139535,
      "lossIfSizedWithoutGap": 0.009347826086956522
    }
  ],
  [
    0.03,
    {
      "exposure": 0.06024096385542169,
      "margin25": 0.0024096385542168677,
      "lossIfSizedWithoutGap": 0.009021739130434782
    },
    {
      "exposure": 0.12048192771084339,
      "margin25": 0.004819277108433735,
      "lossIfSizedWithoutGap": 0.018043478260869564
    }
  ]
]
```
At 3% additional gap, sizing without gap allowance produces 0.9022% or 1.8043% equity loss, breaching the 1% aggregate cap in the second case even with a single position. A stop is not a guaranteed fill. At 25x isolated leverage a 4% adverse move consumes initial margin before maintenance and fees; a 1% stop plus 3% gap therefore cannot be assumed executable before liquidation. Lower instrument leverage or verified larger liquidation buffer is required independently of account sizing. No liquidation count or mark-to-market DD inferred. Previously rejected overlays remain rejected. No new market data or trade trajectories obtained; no new backtest or forward claim.
