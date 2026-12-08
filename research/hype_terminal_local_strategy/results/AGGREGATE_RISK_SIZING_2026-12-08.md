# Aggregate-only risk sizing checkpoint — 2026-12-08
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. 67 trades, 33 positive, 34 nonpositive, mean positive return at 5x 0.1416, mean negative magnitude 0.0437, worst modeled loss 0.0575, round trip cost 0.0015. Frozen 1% cut. No detector changes.
This is a mathematical aggregate sensitivity calculation, NOT execution replay or forward evidence. Constant exposure e=risk/0.0115; k=e/5. Assumes identical trades, linear scaling, no additional costs or stop gaps. Approximate terminal equity upper bound by Jensen: 100*(1+0.1416*k)^33*(1-0.0437*k)^34. Lower bound concentrates positive returns into one trade and negative returns into maximum modeled losses: 100*(1+33*0.1416*k)*(1-risk)^floor(34*0.0437*k/risk)*(1-(34*0.0437*k mod risk)). Rounded source means imply approximate bounds. Six consecutive full stops and all 34 losses consecutive are stress scenarios, not observed drawdown. Margin assumes 25x instrument leverage, not liquidation verification.
```json
[
  {
    "risk": 0.0025,
    "exposure": 0.2173913043478261,
    "margin25": 0.008695652173913044,
    "upper": 114.78388678759599,
    "lower": 112.78072962599211,
    "sixStops": 0.014906561914647898,
    "allLosses": 0.08158546528584609
  },
  {
    "risk": 0.005,
    "exposure": 0.4347826086956522,
    "margin25": 0.017391304347826087,
    "upper": 131.57450668115095,
    "lower": 123.54822664932775,
    "sixStops": 0.029627490643734378,
    "allLosses": 0.15669486394916654
  }
]
```
Missing individual timestamps, fills, mark path, funding and L50/flow replay; monthly equity, actual MTM DD, staged entry, MFE and liquidation counts cannot be inferred. No rejected overlay promoted. No real orders or production changes.
