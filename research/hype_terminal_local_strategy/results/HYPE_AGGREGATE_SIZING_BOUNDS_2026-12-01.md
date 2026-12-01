# Aggregate sizing bounds — 2026-12-01
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md, blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05.
This is a new aggregate mathematical audit, NOT execution replay or forward evidence. Same 67 closed returns assumed linear in exposure; 33 positive and 34 nonpositive inferred from 49.25%. No changed entries or exits. For e <= 3, concavity of log(1+e*r) implies terminal equity >= 100*(531.16/100)^(e/3), assuming all original 3x trade multipliers positive. Jensen within winning/losing groups gives approximate upper bound using rounded group means at 5x: 100*(1+e*.1416/5)^33*(1-e*.0437/5)^34. Bounds conditional on original costs and fills; gap reserve reduces sizing only, does NOT simulate actual gap losses. No MTM, monthly, liquidation or MFE claims.

```json
[
  {
    "risk": 0.0025,
    "gap": 0,
    "exposure": 0.2173913043478261,
    "lower": 112.86325271872076,
    "upper": 114.78388678759599,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "gap": 0.0025,
    "exposure": 0.17857142857142858,
    "lower": 110.4506246424257,
    "upper": 112.0034413530839,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "gap": 0.005,
    "exposure": 0.15151515151515152,
    "lower": 108.79966134209573,
    "upper": 110.1026569515569,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "gap": 0.01,
    "exposure": 0.11627906976744187,
    "lower": 106.68651042557875,
    "upper": 107.67208527946208,
    "sixStops": 0.014906561914647898
  },
  {
    "risk": 0.005,
    "gap": 0,
    "exposure": 0.4347826086956522,
    "lower": 127.38113814249827,
    "upper": 131.57450668115095,
    "sixStops": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "gap": 0.0025,
    "exposure": 0.35714285714285715,
    "lower": 121.99340483902017,
    "upper": 125.33252776481957,
    "sixStops": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "gap": 0.005,
    "exposure": 0.30303030303030304,
    "lower": 118.37366308154719,
    "upper": 121.1457015922433,
    "sixStops": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "gap": 0.01,
    "exposure": 0.23255813953488375,
    "lower": 113.82011506787124,
    "upper": 115.88749383072981,
    "sixStops": 0.029627490643734378
  }
]
```
Reproduce: e=risk/(.01+.0015+gap); lower=100*5.3116**(e/3); upper=100*(1+e*.1416/5)**33*(1-e*.0437/5)**34; sixStops=1-(1-risk)**6. Rounded source means make upper approximate. No production changes.