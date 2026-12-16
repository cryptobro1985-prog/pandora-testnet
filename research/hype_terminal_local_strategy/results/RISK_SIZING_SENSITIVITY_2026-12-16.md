# Risk sizing sensitivity — 2026-12-16
Source: HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. No trade replay; deterministic scenario analysis only. Frozen 1% stop and 0.15% round trip. Extra cost is hypothetical adverse execution/funding reserve, not measured. Exposure = equity risk / (0.0115 + extra cost). Baseline loss = exposure * same denominator. Six-loss scenario uses reported maximum streak but assumes every loss reaches full budget; not historical DD. Gap beyond reserve can exceed budget. No detector or production change.

```json
{
  "rows": [
    {
      "extra_cost": 0,
      "exposure025": 0.2173913043478261,
      "exposure05": 0.4347826086956522,
      "baseline3_loss": 0.0345,
      "baseline5_loss": 0.057499999999999996
    },
    {
      "extra_cost": 0.001,
      "exposure025": 0.19999999999999998,
      "exposure05": 0.39999999999999997,
      "baseline3_loss": 0.037500000000000006,
      "baseline5_loss": 0.0625
    },
    {
      "extra_cost": 0.0025,
      "exposure025": 0.17857142857142858,
      "exposure05": 0.35714285714285715,
      "baseline3_loss": 0.042,
      "baseline5_loss": 0.07
    },
    {
      "extra_cost": 0.005,
      "exposure025": 0.15151515151515152,
      "exposure05": 0.30303030303030304,
      "baseline3_loss": 0.0495,
      "baseline5_loss": 0.0825
    },
    {
      "extra_cost": 0.01,
      "exposure025": 0.11627906976744187,
      "exposure05": 0.23255813953488375,
      "baseline3_loss": 0.0645,
      "baseline5_loss": 0.10749999999999998
    }
  ],
  "streak": [
    {
      "risk": 0.0025,
      "six_loss_dd": 0.014906561914647898
    },
    {
      "risk": 0.005,
      "six_loss_dd": 0.029627490643734378
    },
    {
      "risk": 0.0345,
      "six_loss_dd": 0.18994656364371898
    },
    {
      "risk": 0.0575,
      "six_loss_dd": 0.2990482033172146
    }
  ]
}
```
