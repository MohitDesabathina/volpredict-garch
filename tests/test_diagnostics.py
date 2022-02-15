import numpy as np
import pandas as pd
import pytest
from diagnostics import refits


def test_refit_boundary():
    f = pd.DataFrame(dict(RV=np.ones(100),Naive=1,GJR=1.,Return=-2.,**{"GJR 1% quantile":-2.}))
    f.loc[25,"GJR"]=2
    f.loc[24,"Return"]=-3
    t,c=refits(f,"GJR")
    assert t["Breaches"].tolist()==[1,0,0,0]
    assert t["Max overshoot (pp)"].tolist()==[1,0,0,0]
    assert c[25]==0 and c[26]==pytest.approx(.5-np.log(2))
    assert t.loc[1,"Mean reduction"]==pytest.approx(c[100]/25)
    f.loc[25,"GJR"]=0
    with pytest.raises(ValueError):
        refits(f,"GJR")
