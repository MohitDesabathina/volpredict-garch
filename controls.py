"""Shared revision-aware numeric controls for local synthetic experiments."""
import os
import sqlite3
from pathlib import Path
import streamlit as st
from settings import load,save

def controls(schema,upload_label=None):
    defaults={key:spec[3] for key,spec in schema.items()}
    db=Path(".runtime")/("test-"+os.environ["LAB_PORT"]+".db" if os.environ.get("LAB_BROWSER")=="1" else "scenario.db")
    if "revision" not in st.session_state:
        try:
            revision,initial=load(db,defaults)
            if not all(spec[1]<=initial[key]<=spec[2] for key,spec in schema.items()):
                raise ValueError
            st.session_state.revision=revision
            st.session_state.initial=initial
        except (ValueError,OSError,sqlite3.Error):
            st.error("Settings unavailable. Preserve the original database and check the local folder.")
            st.stop()
    with st.expander("Experiment settings"):
        columns=st.columns(3)
        data={}
        for i,(key,(label,lo,hi,default,step)) in enumerate(schema.items()):
            data[key]=columns[i%3].number_input(label,lo,hi,st.session_state.initial[key],step)
        upload=st.file_uploader(upload_label,type="csv") if upload_label else None
    if st.button("Save synthetic settings",disabled=upload is not None):
        try:
            st.session_state.revision=save(db,st.session_state.revision,data)
            st.success("Settings saved")
        except (ValueError,OSError,sqlite3.Error):
            st.error("Could not save. Reload to check for newer settings.")
    st.caption(f"Saved revision {st.session_state.revision} · "+("Synthetic inputs" if upload is None else "Session-only CSV"))
    return data,upload
