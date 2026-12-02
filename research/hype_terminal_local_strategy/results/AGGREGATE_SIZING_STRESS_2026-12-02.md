# Aggregate sizing stress bounds — 2026-12-02
Research only; not event replay. Source HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. 67 trades, 33 wins, 34 losses, mean 5x returns +0.1416/-0.0437, 3x final factor 5.3116, worst modeled notional loss 0.0115. Assume identical fills and exits, linear scaling, extra uniform roundtrip cost s on every trade, no funding beyond original assumptions. For risk r, exposure e=r/(0.0115+s). Concavity of log wealth implies lower log factor e/3*log(5.3116); additional cost reduces each log return by at most -log(1-e*s/(1-e*0.0115)). Jensen within original win/loss groups gives upper log factor 33*log(1+e/5*0.1416-e*s)+34*log(1-e/5*0.0437-e*s). Approximate bounds due to rounded source statistics. Six consecutive capped losses stress = 1-(1-r)^6, not maximum DD. No claim about actual gaps, liquidation, MTM, monthly or forward results. Extra cost 1% breaks profitability under these assumptions. Frozen D250 and rejected overlays unchanged.

```json
[
  {
    "risk": 0.0025,
    "slip": 0,
    "exposure": 0.2173913043478261,
    "lower": 112.86325271872076,
    "upper": 114.78388678759599,
    "sixLossDD": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "slip": 0.001,
    "exposure": 0.19999999999999998,
    "lower": 110.28458439372339,
    "upper": 112.02194244991801,
    "sixLossDD": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "slip": 0.003,
    "exposure": 0.1724137931034483,
    "lower": 106.31517496739575,
    "upper": 107.7731202809193,
    "sixLossDD": 0.014906561914647898
  },
  {
    "risk": 0.0025,
    "slip": 0.01,
    "exposure": 0.11627906976744187,
    "lower": 98.67562737004437,
    "upper": 99.60614704022812,
    "sixLossDD": 0.014906561914647898
  },
  {
    "risk": 0.005,
    "slip": 0,
    "exposure": 0.4347826086956522,
    "lower": 127.38113814249827,
    "upper": 131.57450668115095,
    "sixLossDD": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "slip": 0.001,
    "exposure": 0.39999999999999997,
    "lower": 121.61901608617738,
    "upper": 125.35068172284723,
    "sixLossDD": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "slip": 0.003,
    "exposure": 0.3448275862068966,
    "lower": 113.01148727485419,
    "upper": 116.0618278817488,
    "sixLossDD": 0.029627490643734378
  },
  {
    "risk": 0.005,
    "slip": 0.01,
    "exposure": 0.23255813953488375,
    "lower": 97.3395173295289,
    "upper": 99.18296831223056,
    "sixLossDD": 0.029627490643734378
  }
]
```
