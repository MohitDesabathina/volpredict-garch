import streamlit as st
from controls import controls
from engine import parse,synthetic,evaluate,np,csv,names

st.set_page_config(page_title="VolPredict",layout="wide")
st.caption("VOLPREDICT   /   17     •     ROLLING FORECASTS")
st.title("Does complexity help?")
st.write("Compare four models with a 22-day average over the last 100 daily forecasts.")
args,file=controls(dict(seed=("Seed",0,99999,17,1),noise=("RV log noise (%)",5,100,35,5)),
    "Daily CSV · return,rv · 500–2,000 rows in time order")
try:
    raw=None if file is None else file.getvalue()
    key=tuple(args.items()) if raw is None else raw
    if st.session_state.get("forecast_key")!=key:
        st.session_state.forecasts=evaluate(*(synthetic(**args) if raw is None else parse(raw)))
        st.session_state.forecast_key=key
    t,f=st.session_state.forecasts
except (ValueError,csv.Error,np.linalg.LinAlgError,ArithmeticError,RuntimeError):
    st.error("Check numeric percentage returns and positive realized variances. Flat or unstable windows may prevent estimation.")
    st.stop()
best=t.QLIKE.iloc[1:].idxmin()
gain=t.QLIKE.Naive-t.QLIKE[best]
for col,k,v in zip(st.columns(3),["Best challenger","QLIKE reduction","90% set size"],[best,f"{gain:+.4f}",str(t["90% set"].sum())]):
    col.metric(k,v)
st.write(f"{best} beats the baseline on sample loss." if gain>0 else "No challenger beats the baseline on sample loss.")
st.subheader("Forecast variance")
st.line_chart(f[['RV','Naive',best]],height=220)
st.subheader("Loss and tail checks")
st.dataframe(t)
st.caption("Lower QLIKE is better. DM p compares each model to Naive. The confidence set can include several models. One breach is expected in 100 days at 1%.")
st.download_button("Download forecasts and 1% quantiles",f.to_csv(index=False),"forecasts.csv")
from diagnostics import refits
st.subheader("Stability across refits")
model=st.selectbox("Inspect challenger",names[1:],index=names[1:].index(best))
blocks,curve=refits(f,model)
wins=int((blocks["Mean reduction"]>0).sum())
st.write(f"{model} reduced average loss in {wins} of 4 windows. Each window covers 25 forecasts.")
st.line_chart(curve,x_label="Forecast day",y_label="Cumulative QLIKE reduction vs Naive",height=220)
st.dataframe(blocks,hide_index=True)
st.caption("Positive reduction favors the challenger. Overshoot measures losses beyond the 1% quantile in percentage points. Selecting the best model on these dates can overstate future performance.")
st.download_button("Download refit diagnostics",blocks.assign(Model=model).to_csv(index=False),"refits.csv")
