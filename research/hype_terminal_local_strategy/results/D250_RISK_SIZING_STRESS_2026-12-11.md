# D250 risk sizing stress checkpoint — 2026-12-11
Analytical stress test only; no event replay or independent forward evidence. Source blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05: frozen 1% stop, 0.15% round trip cost, six-loss streak. Gap scenarios are hypothetical, not calibrated. Formula exposure = risk/(0.01+0.0015+gap); margin25 = exposure/25; sixLossDD = 1-(1-risk)^6. Funding excluded because unavailable; realized losses can exceed budget. No liquidation inference. Same formula for long and short in normalized linear notional approximation. Original baseline unchanged; rejected overlays remain rejected.

```json
[
  {
    "gap": 0,
    "risk": 0.0025,
    "exposure": 0.2173913043478261,
    "margin25": 0.008695652173913044,
    "sixLossDD": 0.014906561914647898,
    "baseline3Loss": 0.0345,
    "baseline5Loss": 0.057499999999999996
  },
  {
    "gap": 0,
    "risk": 0.005,
    "exposure": 0.4347826086956522,
    "margin25": 0.017391304347826087,
    "sixLossDD": 0.029627490643734378,
    "baseline3Loss": 0.0345,
    "baseline5Loss": 0.057499999999999996
  },
  {
    "gap": 0.001,
    "risk": 0.0025,
    "exposure": 0.19999999999999998,
    "margin25": 0.008,
    "sixLossDD": 0.014906561914647898,
    "baseline3Loss": 0.037500000000000006,
    "baseline5Loss": 0.0625
  },
  {
    "gap": 0.001,
    "risk": 0.005,
    "exposure": 0.39999999999999997,
    "margin25": 0.016,
    "sixLossDD": 0.029627490643734378,
    "baseline3Loss": 0.037500000000000006,
    "baseline5Loss": 0.0625
  },
  {
    "gap": 0.0025,
    "risk": 0.0025,
    "exposure": 0.17857142857142858,
    "margin25": 0.007142857142857143,
    "sixLossDD": 0.014906561914647898,
    "baseline3Loss": 0.042,
    "baseline5Loss": 0.07
  },
  {
    "gap": 0.0025,
    "risk": 0.005,
    "exposure": 0.35714285714285715,
    "margin25": 0.014285714285714285,
    "sixLossDD": 0.029627490643734378,
    "baseline3Loss": 0.042,
    "baseline5Loss": 0.07
  },
  {
    "gap": 0.005,
    "risk": 0.0025,
    "exposure": 0.15151515151515152,
    "margin25": 0.006060606060606061,
    "sixLossDD": 0.014906561914647898,
    "baseline3Loss": 0.0495,
    "baseline5Loss": 0.0825
  },
  {
    "gap": 0.005,
    "risk": 0.005,
    "exposure": 0.30303030303030304,
    "margin25": 0.012121212121212121,
    "sixLossDD": 0.029627490643734378,
    "baseline3Loss": 0.0495,
    "baseline5Loss": 0.0825
  },
  {
    "gap": 0.01,
    "risk": 0.0025,
    "exposure": 0.11627906976744187,
    "margin25": 0.004651162790697675,
    "sixLossDD": 0.014906561914647898,
    "baseline3Loss": 0.0645,
    "baseline5Loss": 0.10749999999999998
  },
  {
    "gap": 0.01,
    "risk": 0.005,
    "exposure": 0.23255813953488375,
    "margin25": 0.00930232558139535,
    "sixLossDD": 0.029627490643734378,
    "baseline3Loss": 0.0645,
    "baseline5Loss": 0.10749999999999998
  }
]
```
