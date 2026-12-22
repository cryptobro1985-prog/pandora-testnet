# Diagnostic stop-only gap stress, not causal replay.
import json,sys,hashlib
raw=open(sys.argv[1],'rb').read()
t=sorted([z for p in json.loads(raw) for z in p['trades']],key=lambda z:z['entry_ms'])
assert all(a['exit_ms']<=b['entry_ms'] for a,b in zip(t,t[1:]))
print('sha256',hashlib.sha256(raw).hexdigest())
for s in ['LOW','HIGH','ALL']:
 a=[z for z in t if s=='ALL' or z['side']==s]
 for r in [.0025,.005]:
  for gap in [.0025,.01,.03]:
   n=r/.014; eq=peak=100; dd=0
   for z in a:
    eq*=1+n*(z['net']-.0025-gap*z['stop'])
    peak=max(peak,eq);dd=max(dd,1-eq/peak)
   print(s,len(a),r,gap,eq,dd,n*(.014+gap))
# Input: prior d250_reconstruction.json, 75 retrospective diagnostic trades.
# Base net includes 0.15% costs. Extra 0.25% on all trades, gap only on stops.
# No funding, mark-to-market, liquidation or forward claim.
