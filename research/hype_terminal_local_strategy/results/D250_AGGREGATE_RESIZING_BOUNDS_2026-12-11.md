# Frozen 67-trade aggregate resizing bounds — 2026-12-11
Source HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. No detector changes. This is a new analytical bound, not execution replay.
Assume identical sequential fills and linear scaling of net returns with account exposure, no additional funding, gaps or nonlinear costs. Original 5x terminal multiple 13.0886, 33 positive and 34 nonpositive trades (49.25% of 67), mean positive return .1416 and mean losing return -.0437, rounded. Worst original trade -.0575. Risk budget r as fraction of equity, exposure x=r/.0115, a=x/5. For each original net return t, concavity gives log(1+a*t)>=a*log(1+t). Jensen within win/loss groups gives upper bound. Reproduce in Python:
```python
for r in [.0025,.005]:
    x=r/.0115
    a=x/5
    lo=100*13.0886**a
    hi=100*(1+a*.1416)**33*(1-a*.0437)**34
    dd=1-(1-r)**34
    print(r,x,lo,hi,dd)
```
Results (approximate due to rounded source): risk .25%: exposure .217391x, terminal $111.83–114.78, conservative closed DD ceiling 8.16%; risk .5%: exposure .434783x, terminal $125.06–131.57, closed DD ceiling 15.67%. DD ceiling assumes all 34 nonpositive trades at worst modeled loss, not actual DD. No claim about intratrade DD or liquidation. These are bounds conditional on the original sample, not forward results. No change to rejected overlays. Individual fills, timestamps, funding, mark prices, and microstructure paths still required for matched replay; no new entry or exit rule promoted.
