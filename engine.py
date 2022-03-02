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

