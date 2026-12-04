# Stop-gap sensitivity: fixed 1% frozen-entry cut — 2026-12-04

Analytical stress calculation, NOT historical replay. Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. Round-trip cost 0.0015 from source; extra adverse stop gap is hypothetical, not measured. No funding estimate; no liquidation claim. Same formula for LONG and SHORT in entry-normalized linear notional. Risk sizing uses equity * risk / (0.01 + 0.0015 + gap). Six-stop drawdown assumes six consecutive full budget losses and resizing, not historical DD. Gap beyond assumed stress can exceed budget. No detector changes or promotion of rejected overlays.

```json
[
  {
    "gap": 0,
    "risk": 0.0025,
    "exposure": 0.2173913043478261,
    "notional100": 21.73913043478261,
    "margin25x": 0.8695652173913043,
    "baseline3xLoss": 0.0345,
    "baseline5xLoss": 0.057499999999999996,
    "sixStopDD": 0.014906561914647898
  },
  {
    "gap": 0,
    "risk": 0.005,
    "exposure": 0.4347826086956522,
    "notional100": 43.47826086956522,
    "margin25x": 1.7391304347826086,
    "baseline3xLoss": 0.0345,
    "baseline5xLoss": 0.057499999999999996,
    "sixStopDD": 0.029627490643734378
  },
  {
    "gap": 0.001,
    "risk": 0.0025,
    "exposure": 0.19999999999999998,
    "notional100": 20,
    "margin25x": 0.8,
    "baseline3xLoss": 0.037500000000000006,
    "baseline5xLoss": 0.0625,
    "sixStopDD": 0.014906561914647898
  },
  {
    "gap": 0.001,
    "risk": 0.005,
    "exposure": 0.39999999999999997,
    "notional100": 40,
    "margin25x": 1.6,
    "baseline3xLoss": 0.037500000000000006,
    "baseline5xLoss": 0.0625,
    "sixStopDD": 0.029627490643734378
  },
  {
    "gap": 0.0025,
    "risk": 0.0025,
    "exposure": 0.17857142857142858,
    "notional100": 17.857142857142858,
    "margin25x": 0.7142857142857143,
    "baseline3xLoss": 0.042,
    "baseline5xLoss": 0.07,
    "sixStopDD": 0.014906561914647898
  },
  {
    "gap": 0.0025,
    "risk": 0.005,
    "exposure": 0.35714285714285715,
    "notional100": 35.714285714285715,
    "margin25x": 1.4285714285714286,
    "baseline3xLoss": 0.042,
    "baseline5xLoss": 0.07,
    "sixStopDD": 0.029627490643734378
  },
  {
    "gap": 0.005,
    "risk": 0.0025,
    "exposure": 0.15151515151515152,
    "notional100": 15.151515151515152,
    "margin25x": 0.6060606060606061,
    "baseline3xLoss": 0.0495,
    "baseline5xLoss": 0.0825,
    "sixStopDD": 0.014906561914647898
  },
  {
    "gap": 0.005,
    "risk": 0.005,
    "exposure": 0.30303030303030304,
    "notional100": 30.303030303030305,
    "margin25x": 1.2121212121212122,
    "baseline3xLoss": 0.0495,
    "baseline5xLoss": 0.0825,
    "sixStopDD": 0.029627490643734378
  },
  {
    "gap": 0.01,
    "risk": 0.0025,
    "exposure": 0.11627906976744187,
    "notional100": 11.627906976744187,
    "margin25x": 0.4651162790697675,
    "baseline3xLoss": 0.0645,
    "baseline5xLoss": 0.10749999999999998,
    "sixStopDD": 0.014906561914647898
  },
  {
    "gap": 0.01,
    "risk": 0.005,
    "exposure": 0.23255813953488375,
    "notional100": 23.255813953488374,
    "margin25x": 0.930232558139535,
    "baseline3xLoss": 0.0645,
    "baseline5xLoss": 0.10749999999999998,
    "sixStopDD": 0.029627490643734378
  }
]
```

Reproduce: for gap in [0,.001,.0025,.005,.01], risk in [.0025,.005], compute loss=.01+.0015+gap; exposure=risk/loss; notional100=100*exposure; margin25x=notional100/25; baseline3xLoss=3*loss; baseline5xLoss=5*loss; sixStopDD=1-(1-risk)^6. All loss/DD fields are fractions. Historical per-trade trajectories still missing; monthly returns, MTM DD, fills and liquidation count not established.
