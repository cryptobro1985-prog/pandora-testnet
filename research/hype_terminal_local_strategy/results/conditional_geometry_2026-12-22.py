# Diagnostic only: offline strict labels, NOT D250 signals or trade replay.
# Input: GitHub Actions artifact 13950238744 ZIP.
import zipfile,gzip,json,sys,statistics as s,bisect
z=zipfile.ZipFile(sys.argv[1]); out=[]
for n in z.namelist():
 if not n.endswith('/compact_1m.jsonl.gz') or '/LOCAL116/' in n: continue
 rows=[json.loads(l) for l in gzip.GzipFile(fileobj=z.open(n))]; ts=[r['ts_ms'] for r in rows]; labels=json.loads(gzip.decompress(z.read(n.replace('compact_1m.jsonl.gz','labels.json.gz'))))['strict']; groups={k:[] for k in ('LOW','HIGH')}
 for l in labels:
  t=l['extreme_interval_end_ms']; d=t+250*60000; a=bisect.bisect_left(ts,t); b=bisect.bisect_left(ts,d)
  if b>=len(rows) or ts[b]!=d or b-a!=250 or any(r.get('gap') for r in rows[a:b+1]): continue
  p=l['extreme_price']; side=l['side']; sign=1 if side=='LOW' else -1; price=rows[b]['close']; available=l['label_available_ms']<=d
  if not available: continue
  extension=any(r['low']<p for r in rows[a+1:b+1]) if sign==1 else any(r['high']>p for r in rows[a+1:b+1])
  if extension: continue
  groups[side].append(100*sign*(price/p-1))
 out.append({'period':n.split('/')[-2],**{k:{'n':len(v),'median_displacement_pct':s.median(v) if v else None} for k,v in groups.items()}})
print(json.dumps(out,indent=2))
# Observed LOW/HIGH n and median percent:
# May 32/29 1.9503/1.7642; June 39/38 2.7429/2.9334
# July 22/24 1.8646/1.1971; August 30/32 1.8746/1.4718
# September 36/34 1.6592/2.1991; Oct-Nov 38/38 1.3774/1.3102
# Does not apply D250 thresholds or opposite-local veto; no fills, no PnL.
