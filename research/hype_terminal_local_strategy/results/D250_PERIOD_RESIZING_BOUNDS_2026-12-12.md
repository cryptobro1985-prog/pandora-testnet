# D250 period-level resizing bounds — 2026-12-12
Research only. New aggregate analysis, not event replay.
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. Original 5x period endpoints: 100, 471.51, 755.2, 583.32, 1037.06, 1308.86. 67 total sequential trades, worst modeled loss 5.75%, costs 0.15% notional.
For each period let Q=end/start, a=r/0.0575, x_i=log(1+original equity return). Resized log return is sum f(x_i), f(x)=log(1-a+a exp(x)). Convexity gives Jensen lower bound n*f(log(Q)/n), NOT a*log(Q) as upper; the latter is a weaker lower bound. An upper bound follows from x_i >= log(0.9425), concentrating all excess log return into one trade. With n<=67, use n=67 for conservative upper bound (adding minimum-loss observations expands feasible set). Lower bound use n=67 by convexity. No period trade counts assumed.

| Period | 0.25% risk return % | 0.5% risk return % |
|---|---:|---:|
| May | 7.055 to 846.941 | 14.601 to 1432.980 |
| Jul12-Aug07 | 2.076 to 275.207 | 4.195 to 464.043 |
| Aug08-Sep01 | -1.114 to 122.926 | -2.217 to 205.968 |
| Sep01-Oct01 | 2.544 to 307.562 | 5.152 to 518.877 |
| Oct04-Nov03 | 1.019 to 212.849 | 2.048 to 358.363 |

Reproduce in Python: `f=lambda x: math.log1p(a*math.expm1(x)); lower=math.expm1(67*f(math.log(Q)/67)); upper=math.expm1(66*f(math.log(.9425))+f(math.log(Q)-66*math.log(.9425)))`. Rounded source endpoints imply approximate bounds. These are loose marginal bounds, not jointly attainable. No new funding, slippage, mark-to-market, liquidation or MFE evidence; no trade paths available. Frozen entry and rejected overlays unchanged.
