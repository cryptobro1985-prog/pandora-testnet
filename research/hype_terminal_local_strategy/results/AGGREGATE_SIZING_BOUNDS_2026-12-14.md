# Aggregate-only sizing bounds — 2026-12-14
Source blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05 (HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md). No individual fills available. This is NOT a replay or forward test.
33 positive trades, 34 nonpositive, reported mean equity returns at 5x +14.16% and -4.37%. Assuming linear notional scaling and identical fills/costs, Jensen's inequality gives an approximate upper bound on terminal equity: 100*(1+0.1416*e/5)^33*(1-0.0437*e/5)^34. Rounded source means limit precision. Gap reserve changes sizing only; actual extra gap costs would lower the bound. Six consecutive full budget losses give 1-(1-risk)^6, not a bound on total drawdown. No liquidation or MTM claim.
Sizing e=risk/(0.01+0.0015+gap); gap scenarios are assumptions, not measured. Results:
```json
[
  {
    "risk": 0.0025,
    "gap": 0,
    "exposure": 0.2173913043478261,
    "upper": 114.78388678759599,
    "streak": 0.014906561914647898,
    "baselineGapLoss": 0.0025
  },
  {
    "risk": 0.0025,
    "gap": 0.001,
    "exposure": 0.19999999999999998,
    "upper": 113.53042212397516,
    "streak": 0.014906561914647898,
    "baselineGapLoss": 0.0025
  },
  {
    "risk": 0.0025,
    "gap": 0.003,
    "exposure": 0.1724137931034483,
    "upper": 111.56819187014305,
    "streak": 0.014906561914647898,
    "baselineGapLoss": 0.0025
  },
  {
    "risk": 0.005,
    "gap": 0,
    "exposure": 0.4347826086956522,
    "upper": 131.57450668115095,
    "streak": 0.029627490643734378,
    "baselineGapLoss": 0.005
  },
  {
    "risk": 0.005,
    "gap": 0.001,
    "exposure": 0.39999999999999997,
    "upper": 128.743292688918,
    "streak": 0.029627490643734378,
    "baselineGapLoss": 0.005
  },
  {
    "risk": 0.005,
    "gap": 0.003,
    "exposure": 0.3448275862068966,
    "upper": 124.36803702932167,
    "streak": 0.029627490643734378,
    "baselineGapLoss": 0.005
  }
]
```
D250 unchanged; rejected overlays remain rejected. Missing individual timestamped fills, mark path, funding and microstructure; no monthly or forward metrics inferred.
