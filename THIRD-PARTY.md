# Notices and audit

CPython 3.14.11 is provided separately as a Python standalone archive under the terms of its included licenses. Python uses PSF licensing. Streamlit uses Apache-2.0, pandas and Altair use BSD-3-Clause, NumPy includes BSD, MIT and other components. Refer to each installed wheel's dist-info for complete text and bundled notices. Node and Chrome are external testing tools. This private source export excludes installed packages.

Run scripts/audit.py with the installed interpreter for registry metadata. The retained docs/audit.json covers the Windows environment. The check is limited to PyPI release metadata. It records GHSA-rr9w-vmjp-9cg9 for Pillow 13.0.0 with no listed fix. Review this again before distribution. The application does not call ImageMath or process user-supplied images. arch uses NCSA licensing. SciPy uses a BSD license.
