import pytest
from engine import *
from arch.univariate import GARCH,EGARCH,Normal

@pytest.mark.parametrize('kind',names[1:4])
def test_arch(kind):
    y,_=synthetic(17,20)
    a=GARCH(p=1,o=int(kind=='GJR'),q=1) if kind!='EGARCH' else EGARCH(p=1,o=1,q=1)
    p=np.array([.01,.12,.86,0 if kind=='GARCH' else .04])
    params=p[:3] if kind=='GARCH' else p[[0,1,3,2]]
    ref=a.compute_variance(params,y,np.empty_like(y),a.backcast(y),a.variance_bounds(y))
    init=ref[0]
    v=path(kind,p,y,init)[:-1]
    np.testing.assert_allclose(v,ref,atol=1e-9)
    assert nll(y,v)==pytest.approx(-Normal().loglikelihood([],y,ref))

def test_future():
    y,v=synthetic(17,20)
    first=forecast(y,v)
    y[-37:]*=1.4
    v[-37:]*=2
    second=forecast(y,v)
    np.testing.assert_allclose(first[:64],second[:64])
    assert first[0,0]==pytest.approx(v[-122:-100].mean())
    assert (first>0).all()

def test_metrics():
    y,v=synthetic(17,20)
    t,f=evaluate(y,v)
    from diagnostics import refits
    for model in t.index[1:]:
        blocks,curve=refits(f,model)
        assert blocks["Breaches"].sum()==t.loc[model,"1% breaches"]
        assert curve[100]/100==pytest.approx(t.QLIKE.Naive-t.QLIKE[model])
        assert blocks["Mean reduction"].mean()==pytest.approx(curve[100]/100)
    assert t['90% set'].any() and t.QLIKE.min()>=0
    assert (t['1% breaches']>=0).all()
    assert np.allclose(f['GJR 1% quantile'],ndtri(.01)*np.sqrt(f.GJR))
    assert dm(np.arange(100.))<.01

def test_parse():
    raw=('return,rv\n'+'1,1\n2,2\n'*250).encode()
    assert len(parse(raw)[0])==500
    for b in (b'',raw.replace(b'2,2',b'nan,1'),raw.replace(b'1,1',b'1,-1'),raw+b'bad'):
        with pytest.raises(ValueError):
            parse(b)
