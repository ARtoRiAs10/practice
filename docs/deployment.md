# Deployment — DSA Practice

Two artifacts, both free:

## 1. Library/CLI (PyPI-ready)
```bash
python -m build && twine check dist/*      # verified in CI locally
twine upload dist/*                        #needs your PyPI token
pip install dsa-practice                   # users then run: dsa sort 5,2,9,1
```
Zero runtime dependencies — installs anywhere Python ≥3.11 runs.

## 2. Playground (Streamlit Community Cloud — free)
1. [share.streamlit.io](https://share.streamlit.io) → New app deployment
2. Repo: this repo · Branch: `main` (after merge) or the upgrade branch ·
   **Main file path: `streamlit_app.py`**
3. The cloud installs the root `requirements.txt` (Streamlit only — the
   library is stdlib-only) and serves your app URL. No env vars/secrets needed.

Local equivalent: `streamlit run streamlit_app.py`.

Not applicable: Vercel/Docker servers — there's no backend service to host;
the package + playground cover the deployment story for a practice library.
