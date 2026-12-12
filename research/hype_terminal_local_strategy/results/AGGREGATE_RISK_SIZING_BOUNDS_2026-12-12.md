# Aggregate risk-sizing bounds — 2026-12-12
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. 67 sequential trades, 33 positive, 34 nonpositive, original 5x terminal factor 13.0886. No trade paths available in this calculation.

For fixed exposure e=r/(0.0115+g), a=e/5, and original equity returns x_i, concavity gives log(1+a*x_i)>=a*log(1+x_i) for 0<=a<=1. Jensen gives upper bound by group means. Lower=100*13.0886^a; upper=100*(1+a*0.1416)^33*(1-a*0.0437)^34. Approximate due to rounded source. Gap g is sizing reserve ONLY, not realized execution cost; bounds conditional on unchanged original fills and costs, not a gap replay. Six full budget losses = 1-(1-r)^6, not max DD. Margin fraction assumes 25x, not liquidation verification. No financial recommendation.

```json
[
  {
    "risk": 0.0025,
    "gap": 0,
    "exposure": 0.2173913043478261,
    "margin25": 0.008695652173913044,
    "lower": 111.8305790676164,
    "upper": 114.78388678759599,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "gap": 0.0025,
    "exposure": 0.17857142857142858,
    "margin25": 0.007142857142857143,
    "lower": 109.61980942068182,
    "upper": 112.0034413530839,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "gap": 0.005,
    "exposure": 0.15151515151515152,
    "margin25": 0.006060606060606061,
    "lower": 108.10486738298819,
    "upper": 110.1026569515569,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "gap": 0.01,
    "exposure": 0.11627906976744187,
    "margin25": 0.004651162790697675,
    "lower": 106.16326347963434,
    "upper": 107.67208527946208,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.005,
    "gap": 0,
    "exposure": 0.4347826086956522,
    "margin25": 0.017391304347826087,
    "lower": 125.060784145984,
    "upper": 131.57450668115095,
    "sixStops": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "gap": 0.0025,
    "exposure": 0.35714285714285715,
    "margin25": 0.014285714285714285,
    "lower": 120.165026174266,
    "upper": 125.33252776481957,
    "sixStops": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "gap": 0.005,
    "exposure": 0.30303030303030304,
    "margin25": 0.012121212121212121,
    "lower": 116.86662351893465,
    "upper": 121.1457015922433,
    "sixStops": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "gap": 0.01,
    "exposure": 0.23255813953488375,
    "margin25": 0.00930232558139535,
    "lower": 112.70638512646262,
    "upper": 115.88749383072981,
    "sixStops": 0.029627490643734378
  }
]
```

No new detector fitting, no exit overlays promoted. Monthly equity, MTM DD, actual gap fills, funding and liquidation remain unverified. This is aggregate mathematical analysis, not event replay or unseen forward.
