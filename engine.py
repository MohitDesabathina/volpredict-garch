"""Daily percentage returns. Gaussian likelihood conditional on a fixed backcast."""
import csv,io,math
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import ndtr,ndtri
from scipy.signal import lfilter
from arch.bootstrap import MCS

names=['Naive','GARCH','GJR','EGARCH','HAR-RV']

def synthetic(seed,noise):
    g=np.random.default_rng(seed)
    z=g.normal(size=700)
    v=np.ones(700)
    for i in range(1,len(z)):
        v[i]=.03+(.1*z[i-1]**2+.87)*v[i-1]
    s=noise/100
    return z*np.sqrt(v),v*np.exp(s*g.normal(size=len(z))-s*s/2)

def parse(raw):
    if len(raw)>100000:
        raise ValueError
    rows=list(csv.reader(io.StringIO(raw.decode('utf-8-sig')),strict=True))
    if not 501<=len(rows)<=2001 or rows[0]!=['return','rv'] or any(len(r)!=2 for r in rows[1:]):
        raise ValueError
    y,v=np.array(rows[1:],float).T
    if not ((abs(y)<=30)&(v>=.0001)&(v<=1000)).all() or min(y.std(),v.std())<1e-6:
        raise ValueError
    return y,v

def path(kind,p,y,init):
    # Output includes the one-step forecast beyond the last available return.
    w,a,b,g=p
    if kind=='EGARCH':
        out=[math.log(init)]
        for r in y:
            z=r*math.exp(-.5*out[-1])
            h=w+a*(abs(z)-math.sqrt(2/math.pi))+g*z+b*out[-1]
            out.append(max(-16.,min(16.,h)))
        return np.exp(out)
    shocks=w+(a+g*(y<0))*y**2
    return np.r_[init,lfilter([1.],[1.,-b],shocks,zi=[b*init])[0]]

