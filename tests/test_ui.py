import os
from pathlib import Path
from streamlit.testing.v1 import AppTest

def test_dashboard(monkeypatch):
    monkeypatch.setenv("LAB_BROWSER","1")
    monkeypatch.setenv("LAB_PORT","ui-"+os.urandom(8).hex())
    def start():
        return AppTest.from_file(str(Path(__file__).resolve().parents[1]/"app.py"),default_timeout=40).run()
    at=start()
    assert not at.exception and len(at.metric)>=2
    new=at.number_input[0].value+1
    at.number_input[0].set_value(new)
    at.button[0].click().run()
    assert not at.exception and at.success[0].value=="Settings saved"
    at=start()
    assert at.number_input[0].value==new and not at.exception
