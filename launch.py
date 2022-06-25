import os
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
os.chdir(root)
runtime = root/".runtime"
runtime.mkdir(exist_ok=True)
for key in ("HOME","USERPROFILE","TMP","TEMP","TMPDIR","MPLCONFIGDIR","XDG_CACHE_HOME"):
    os.environ[key]=str(runtime)
os.environ.update(STREAMLIT_BROWSER_GATHER_USAGE_STATS="false",OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
test = os.environ.get("LAB_BROWSER") == "1"
port=int(os.environ["LAB_PORT"]) if test else 8817
if test:
    (runtime/("pid-"+str(port))).write_text(str(os.getpid()),encoding="ascii")
from streamlit.web import cli
sys.argv=["streamlit","run","app.py","--server.headless=true","--server.address=127.0.0.1",
          f"--server.port={port}","--server.fileWatcherType=none","--browser.gatherUsageStats=false",
          "--server.maxUploadSize=2","--server.enableXsrfProtection=true","--server.enableCORS=true",
          "--theme.base="+("dark" if test and os.environ.get("LAB_DARK")=="1" else "light")]
raise SystemExit(cli.main())
