from pathlib import Path
import json,csv
from scipy.optimize import brentq,minimize_scalar
from fractions import Fraction
from functools import lru_cache
w=Path(__file__).parent
g=json.loads((w/'work/geometry/wing_certificates.json').read_text())
L=list(csv.DictReader((w/'reference/limits.csv').open()))
for case in [1,2]:
 for mode in [0,1]:
  c,d=[float(1-2*Fraction(g[str(case)+'_station'][key])) for key in ['p','q']]
  r=.12; k=(c+d)/2
  @lru_cache(None)
  def envelope(v,t):
   def loss(m):return .02/(v*m-t)-t/(2*m)
   if not mode:return -loss(1.)
   l=.88+abs(t);u=1.12-abs(t)
   return -min(loss(l),loss(u),minimize_scalar(loss,bounds=(l,u),method='bounded',options={'xatol':1.e-15}).fun)
  P=lambda t:envelope(c,t)
  R=lambda z:-envelope(d,-z)
  b=brentq(lambda z:R(z)-P(r),-r,r,xtol=1.e-16)
  @lru_cache(None)
  def T(z):return brentq(lambda y:P(y)-R(z),-r,r,xtol=1.e-16)
  def seq(nu,n):
   Z=[-r]
   for j in range(n):
    z=Z[-1]
    Z.append((T(z) if z<b else r+z-b)-2*nu/k)
   return Z
  rows=[a for a in L if int(a['pair'])==case and int(a['model'])==mode]
  last=None
  for row in rows:
   n=int(row['K'])-1
   nu=brentq(lambda x:seq(x,n)[-1]-b,0,.038,xtol=1e-16)
   assert float(row['lo'])<=nu<=float(row['hi'])
   z=seq(nu,n)
   if last:
    old,X=last
    H=1
    for a,y in zip(X[1:-1],z[1:-2]):
     H=1+H*(T(a)-T(y))/(a-y)
    pred=k*(b-z[-2])/(2*H)
    print(case,mode,n,nu-old,pred,H,abs(pred-(nu-old)))
    assert abs(pred-(nu-old))<2e-14
   last=nu,z
print('PASS')
