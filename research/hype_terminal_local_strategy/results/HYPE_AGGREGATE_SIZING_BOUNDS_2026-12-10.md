# Aggregate sizing bounds — 2026-12-10
Research only; not event replay or independent forward. Source HYPE_ASYMMETRIC_RISK_FINAL_2026-11-12.md blob be76b9a61c86ec59c94b885eea4b15ee97cc1c05. Frozen 67 sequential trades, 33 positive, 34 negative, 3x final 531.16, 5x group mean returns +14.16%/-4.37%, 1% cut and 0.15% cost.
For unchanged net per-notional returns p_i, log equity L(x)=sum log(1+x*p_i) is concave, so L(x)>=x/3*L(3) for 0<=x<=3. Jensen within each sign group gives upper bound. Rounding conservatively accounted for. Gap reserve g is used ONLY to size x=r/(.0115+g); bounds are for original fills, NOT gap-adjusted realized returns. Six full-budget losses compound to 1-(1-r)^6; not a drawdown bound. Baseline gap loss is hypothetical 5*(.0115+g). No new detector or exit overlay.
Reproduce with JS:
```js
const rows=[.0025,.005].flatMap(r=>[0,.001,.003,.01].map(g=>{const x=r/(.0115+g);return {risk:r,gap:g,exposure:x,lower:100*Math.exp(x/3*Math.log(5.31155)),upper:100*Math.exp(33*Math.log1p(x*.14165/5)+34*Math.log1p(-x*.04365/5)),sixStops:1-(1-r)**6,baselineGapLoss:5*(.0115+g)}})); console.log(rows);
```
```json
[
  {
    "risk": 0.0025,
    "gap": 0,
    "exposure": 0.2173913043478261,
    "lower": 112.86317573125673,
    "upper": 114.80057226943931,
    "sixStops": 0.014906561914647898,
    "baselineGapLoss": 0.057499999999999996
  },
  {
    "risk": 0.0025,
    "gap": 0.001,
    "exposure": 0.19999999999999998,
    "lower": 111.7758767125211,
    "upper": 113.54560751780569,
    "sixStops": 0.014906561914647898,
    "baselineGapLoss": 0.0625
  },
  {
    "risk": 0.0025,
    "gap": 0.003,
    "exposure": 0.1724137931034483,
    "lower": 110.0726401966761,
    "upper": 111.58105967671513,
    "sixStops": 0.014906561914647898,
    "baselineGapLoss": 0.0725
  },
  {
    "risk": 0.0025,
    "gap": 0.01,
    "exposure": 0.11627906976744187,
    "lower": 106.68647149988055,
    "upper": 107.68046477697833,
    "sixStops": 0.014906561914647898,
    "baselineGapLoss": 0.10749999999999998
  },
  {
    "risk": 0.005,
    "gap": 0,
    "exposure": 0.4347826086956522,
    "lower": 127.38096436144536,
    "upper": 131.61268493543022,
    "sixStops": 0.029627490643734378,
    "baselineGapLoss": 0.057499999999999996
  },
  {
    "risk": 0.005,
    "gap": 0.001,
    "exposure": 0.39999999999999997,
    "lower": 124.93846614852713,
    "upper": 128.77767148570157,
    "sixStops": 0.029627490643734378,
    "baselineGapLoss": 0.0625
  },
  {
    "risk": 0.005,
    "gap": 0.003,
    "exposure": 0.3448275862068966,
    "lower": 121.15986119866915,
    "upper": 124.3966807932182,
    "sixStops": 0.029627490643734378,
    "baselineGapLoss": 0.0725
  },
  {
    "risk": 0.005,
    "gap": 0.01,
    "exposure": 0.23255813953488375,
    "lower": 113.82003201094824,
    "upper": 115.90551257072073,
    "sixStops": 0.029627490643734378,
    "baselineGapLoss": 0.10749999999999998
  }
]
```
Missing individual fills, timestamped market/mark paths, funding and actual gaps; cannot calculate monthly equity, MTM DD, side geometry, liquidation or MFE. No claim of live safety. Previously rejected overlays remain rejected.
