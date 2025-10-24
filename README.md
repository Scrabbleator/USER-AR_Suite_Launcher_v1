# A.R. Suite Launcher v1

A lightweight Streamlit **launcher + testbed** that holds 4 widgets, passes variables between them via `st.session_state`, and **saves/loads** a single JSON bundle.

## What’s inside
- **Day Selector / Token Bar** — tab-style context switching tokens
- **Token Tracker** — local cache (simulated save/load)
- **Summary Card** — cross-app export bridge (combined payload)
- **Settings** — launcher controls

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Wire up your real apps
Edit the `tile(...)` calls in `app.py` and replace the example links with your deployed app URLs (e.g., Streamlit Cloud deployments for Worldbuilder, Style Builder, Thoughts App, Climate Builder).

## Save/Load
- **Save** button downloads `ar_suite_state.json`
- **Load** accepts that same file and repopulates all widgets

---
Coproduced with ChatGPT × Anselm Rajah — 2025-10-24
