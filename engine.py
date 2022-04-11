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

def nll(y,v):
    return .5*np.sum(np.log(2*np.pi*v)+y**2/v)

def fit(kind,y):
    init=np.mean(y[:50]**2)
    if init<1e-7:
        raise ValueError
    def unpack(q):
        w,a,b,g=q
        if kind!='EGARCH':
            b*=.999-a-g/2
        return w,a,b,g
    if kind=='EGARCH':
        start=[0,.15,.9,0]
        bounds=[(-3,3),(0,.7),(0,.998),(-.4,.4)]
    else:
        start=[init*.05,.08,.94,0.]
        bounds=[(1e-6,100),(0,.55),(0,1),(0,.6 if kind=='GJR' else 0)]
    def obj(q):
        return nll(y,path(kind,unpack(q),y,init)[:-1])/len(y)
    res=minimize(obj,start,method='L-BFGS-B',bounds=bounds,options={'maxls':50})
    if not res.success:
        res=minimize(obj,start,method='Powell',bounds=bounds)
    if not res.success or not np.isfinite(res.fun):
        raise ValueError
    return unpack(res.x),init

def forecast(y,rv):
    X=np.column_stack([np.ones(len(rv)),*[pd.Series(rv).rolling(n).mean().shift().to_numpy() for n in [1,5,22]]])
    blocks=[]
    for i in range(len(y)-100,len(y),25):
        start=i-400
        preds=[X[i:i+25,-1]]
        for kind in names[1:4]:
            p,init=fit(kind,y[start:i])
            preds.append(path(kind,p,y[start:i+24],init)[400:])
        coeff=np.linalg.lstsq(X[start+22:i],rv[start+22:i],rcond=None)[0]
        preds.append(np.maximum(1e-6,X[i:i+25]@coeff))
        blocks.append(np.column_stack(preds))
    return np.vstack(blocks)

def dm(x):
    z=x-x.mean()
    var=z@z
    for i in range(1,6):
        var+=2*(1-i/6)*(z[i:]@z[:-i])
    return float(2*ndtr(-abs(x.sum())/np.sqrt(var))) if var>1e-14 else np.nan

def evaluate(y,rv):
    f=forecast(y,rv)
    ratio=rv[-100:,None]/f
    loss=ratio-np.log(ratio)-1
    m=MCS(pd.DataFrame(loss,columns=names),size=.1,reps=499,block_size=6,seed=17)
    m.compute()
    risk=ndtri(.01)*np.sqrt(f)
    table=pd.DataFrame({'QLIKE':loss.mean(0),'DM p':[dm(x-loss[:,0]) for x in loss.T],
        '90% set':[name in m.included for name in names],'1% breaches':(y[-100:,None]<risk).sum(0)},index=names)
    frame=pd.DataFrame(f,columns=names)
    frame['RV']=rv[-100:]
    frame['Return']=y[-100:]
    for i,k in enumerate(names):
        frame[k+' 1% quantile']=risk[:,i]
    return table,frame
