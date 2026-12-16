# Aggregate-only sizing bounds — 2026-12-16
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05.
New analysis, not execution replay. Conditional on identical 67 sequential fills and proportional net returns, no size-dependent costs or rounding, let r_i be net notional return. F(x)=sum log(1+x*r_i) is concave, F(0)=0. Thus for 0<=x<=3, equity >=100*(531.16/100)^(x/3) (reported endpoint rounded). Jensen within 33 wins and 34 losses gives upper bound 100*(1+x/5*0.14165)^33*(1-x/5*0.04365)^34, using favorable rounding of reported average 5x returns +14.16%, -4.37%. Exposure scenarios use 1% stop plus 0.15% baseline costs and optionally 0.25% reserve for sizing only; reserve is NOT charged in these conditional bounds. Actual extra costs can invalidate bounds. No claim of realized performance, drawdown or liquidation safety.

[
  {
    "exposure": 0.2173913043478261,
    "lower": 112.86325271872076,
    "upper": 114.80057226943947
  },
  {
    "exposure": 0.4347826086956522,
    "lower": 127.38113814249827,
    "upper": 131.6126849354296
  },
  {
    "exposure": 0.17857142857142858,
    "lower": 110.4506246424257,
    "upper": 112.0168199714093
  },
  {
    "exposure": 0.35714285714285715,
    "lower": 121.99340483902017,
    "upper": 125.36242130757708
  }
]

Reproduce with Python: for x in [.25/1.15,.5/1.15,.25/1.4,.5/1.4]: print(x,100*(5.3116)**(x/3),100*(1+x/5*.14165)**33*(1-x/5*.04365)**34)
Directory fetch failed; individual trade paths unavailable. No D250 changes, no production changes, no orders, no promotion of rejected overlays.