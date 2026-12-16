# Aggregate-only sizing bounds — 2026-12-16
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. Not a replay or independent validation.
67 sequential trades, 33 winners and 34 losers inferred from 49.25%; rounded mean 5x returns +14.16%, -4.37%, worst loss 5.75%, six-loss streak. Assume identical fills and original 0.15% cost, proportional exposure, no additional realized costs. Reserve is sizing only, not charged in these bounds.
For risk r and reserve g, exposure e=r/(.0115+g), k=e/5. Concavity of log gives upper terminal equity using equal returns within each sign; lower bound concentrates positive returns into one trade and negative returns at the loss cap. Rounding intervals are included, assuming conventional rounding.
Reproduce (Python):
```python
import math
for r in [.0025,.005]:
    for g in [0,.001,.003]:
        e=r/(.0115+g); k=e/5
        L=34*.04375; q=math.floor(L/.0575); rem=L-q*.0575
        lo=100*(1+k*33*.14155)*(1-k*.0575)**q*(1-k*rem)
        hi=100*(1+k*.14165)**33*(1-k*.04365)**34
        print(r,g,e,lo,hi,1-(1-r)**6)
```
Risk / reserve / exposure / terminal bounds:
0.25% / 0 / .21739 / $112.77–114.80
0.25% / 0.10% / .20 / $111.82–113.55
0.25% / 0.30% / .17241 / $110.30–111.58
0.50% / 0 / .43478 / $123.52–131.61
0.50% / 0.10% / .40 / $121.92–128.78
0.50% / 0.30% / .34483 / $119.30–124.40
Six full budget losses compound to 1.49% or 2.96% loss respectively, not a maximum drawdown bound. Actual gaps may exceed budget. No inference of monthly returns, mark-to-market DD, side-specific geometry, liquidation or forward performance. No changes to frozen D250, rejected overlays, or production. Missing individual timestamped fills and price/mark/orderbook paths; no replay completed.
