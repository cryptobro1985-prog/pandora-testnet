# Period-level exposure scaling certificate — 2026-12-15
Research only; not a replay. Source HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. D250 unchanged.
For identical sequential fills and proportional net notional returns r_i, positive baseline factors 1+5*r_i, concavity gives log(1+a*r_i) >= (a/5)*log(1+5*r_i) for 0<=a<=5. Thus each period multiplier at a is at least baseline multiplier^(a/5). This is a lower bound, not an estimate; excludes new costs, gaps, funding and changed fills. Rounded source equity introduces rounding uncertainty. a=.2/.4 are illustrative fixed exposures, not validated stop-risk sizing. Positive baseline periods remain positive under these assumptions; negative period sign is unresolved. Periods are source segments, not calendar months.

```json
[
  {
    "period": "May",
    "baseline": 3.7150999999999996,
    "lower02": 0.06399512058302781,
    "lower04": 0.1320856166244917
  },
  {
    "period": "Jul12-Aug07",
    "baseline": 0.6016627431019492,
    "lower02": 0.019020316945473903,
    "lower04": 0.03840240634765424
  },
  {
    "period": "Aug08-Sep01",
    "baseline": -0.22759533898305084,
    "lower02": -0.010276697912127153,
    "lower04": -0.020447785304277266
  },
  {
    "period": "Sep01-Oct01",
    "baseline": 0.7778577796063908,
    "lower02": 0.02328328625649756,
    "lower04": 0.047108683931897044
  },
  {
    "period": "Oct04-Nov03",
    "baseline": 0.2620870537866662,
    "lower02": 0.009354148822436237,
    "lower04": 0.01879579774506479
  }
]
```
Reproduce: e=[100,471.51,755.20,583.32,1037.06,1308.86]; for each consecutive pair calculate (e[i+1]/e[i])**(a/5)-1. Full sample stronger bound using 3x baseline: 100*(531.16/100)**(a/3), a=.2 or .4. No trade-level data retrieved; no MTM, liquidation or forward claim. Rejected overlays remain rejected. No production changes.
