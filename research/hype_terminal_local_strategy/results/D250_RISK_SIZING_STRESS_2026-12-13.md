# D250 risk sizing stress checkpoint — 2026-12-13

Analytical stress test, NOT historical replay. Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05 (67 trades, 22 fixed cuts, six consecutive losses, 1% cut and 0.15% round trip). Frozen D250 unchanged. No overlays promoted.

For both sides, notional/equity = risk/(0.01+0.0015+gap). Gap is adverse execution allowance as fraction of entry notional, not measured historical slippage. Six full-budget losses compound to 1-(1-risk)^6. Extra unbudgeted 1% adverse gap stress = risk + exposure*0.01. Margin25 is arithmetic only, not liquidation verification. Funding not included; add adverse funding reserve before sizing. Aggregate reserved stop risk <=1%. Structural stop may be closer but do not increase exposure without execution evidence.

```json
[
  {
    "gap": 0,
    "risk": 0.0025,
    "exposure": 0.2173913043478261,
    "margin25": 0.008695652173913044,
    "six_loss_dd": 0.014906561914647898,
    "unbudgeted_extra_gap_loss": 0.004673913043478261
  },
  {
    "gap": 0,
    "risk": 0.005,
    "exposure": 0.4347826086956522,
    "margin25": 0.017391304347826087,
    "six_loss_dd": 0.029627490643734378,
    "unbudgeted_extra_gap_loss": 0.009347826086956522
  },
  {
    "gap": 0.001,
    "risk": 0.0025,
    "exposure": 0.19999999999999998,
    "margin25": 0.008,
    "six_loss_dd": 0.014906561914647898,
    "unbudgeted_extra_gap_loss": 0.0045000000000000005
  },
  {
    "gap": 0.001,
    "risk": 0.005,
    "exposure": 0.39999999999999997,
    "margin25": 0.016,
    "six_loss_dd": 0.029627490643734378,
    "unbudgeted_extra_gap_loss": 0.009000000000000001
  },
  {
    "gap": 0.003,
    "risk": 0.0025,
    "exposure": 0.1724137931034483,
    "margin25": 0.006896551724137932,
    "six_loss_dd": 0.014906561914647898,
    "unbudgeted_extra_gap_loss": 0.004224137931034483
  },
  {
    "gap": 0.003,
    "risk": 0.005,
    "exposure": 0.3448275862068966,
    "margin25": 0.013793103448275864,
    "six_loss_dd": 0.029627490643734378,
    "unbudgeted_extra_gap_loss": 0.008448275862068966
  },
  {
    "gap": 0.005,
    "risk": 0.0025,
    "exposure": 0.15151515151515152,
    "margin25": 0.006060606060606061,
    "six_loss_dd": 0.014906561914647898,
    "unbudgeted_extra_gap_loss": 0.004015151515151515
  },
  {
    "gap": 0.005,
    "risk": 0.005,
    "exposure": 0.30303030303030304,
    "margin25": 0.012121212121212121,
    "six_loss_dd": 0.029627490643734378,
    "unbudgeted_extra_gap_loss": 0.00803030303030303
  },
  {
    "gap": 0.01,
    "risk": 0.0025,
    "exposure": 0.11627906976744187,
    "margin25": 0.004651162790697675,
    "six_loss_dd": 0.014906561914647898,
    "unbudgeted_extra_gap_loss": 0.003662790697674419
  },
  {
    "gap": 0.01,
    "risk": 0.005,
    "exposure": 0.23255813953488375,
    "margin25": 0.00930232558139535,
    "six_loss_dd": 0.029627490643734378,
    "unbudgeted_extra_gap_loss": 0.007325581395348838
  }
]
```

Reproduce: for gap in [0,.001,.003,.005,.01], for risk in [.0025,.005], evaluate formulas above. Baseline 3x and 5x exposure imply nominal stop loss 3.45% and 5.75% before extra gap/funding. No trade-level data used, no equity curve, MTM DD, fills, liquidation count or independent forward claimed. Next: matched trade trajectories and mark-price/funding series required.
