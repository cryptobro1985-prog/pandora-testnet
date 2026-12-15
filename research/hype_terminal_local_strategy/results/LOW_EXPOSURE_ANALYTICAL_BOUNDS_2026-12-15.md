# 2026-12-15 — analytical low-exposure bounds, not replay
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. Same 67 sequential trades, unchanged frozen entries and exits, 1% cut and 0.15% round trip. 33 wins, 34 losses inferred from 49.25%. Assumption: net trade returns scale linearly with account exposure, no quantity rounding, additional funding or slippage. No claim about live or MTM.
For exposure x=risk/0.0115 and a=x/3, each original 3x equity return R obeys log(1+aR)>=a log(1+R), by concavity. Thus terminal equity >=100*(531.155/100)^a. The same inequality on every contiguous trade segment implies closed DD <=1-(1-0.18565)^a. Upper equity bound from log(1+u)<=u and rounded 5x mean wins/losses: 100*exp(x*(33*0.14165-34*0.04365)/5). Rounding conservatively accounted for. Reproduce in Python: x=r/.0115; a=x/3; print(100*5.31155**a,100*math.exp(x*(33*.14165-34*.04365)/5),1-(1-.18565)**a).
Results:
```json
[
  {
    "risk": 0.0025,
    "exposure": 0.2173913043478261,
    "lower": 112.86317573125673,
    "upper": 114.87919012796468,
    "ddUpper": 0.014771341272370675
  },
  {
    "risk": 0.005,
    "exposure": 0.4347826086956522,
    "lower": 127.38096436144536,
    "upper": 131.9722832445706,
    "ddUpper": 0.029324490021756522
  }
]
```
These are bounds conditional on the original report, not measured low-risk replay results. Monthly results, side-specific trajectories, fills, funding, liquidation and MFE remain unavailable. No promotion of rejected overlays. No detector changes.
