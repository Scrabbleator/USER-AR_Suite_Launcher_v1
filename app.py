
import streamlit as st
import json
from datetime import datetime

st.set_page_config(page_title="A.R. Suite Launcher v1", page_icon="🧭", layout="wide")

# ---------- Session State Bus ----------
DEFAULT_STATE = {
    "meta": {
        "version": "1.0",
        "last_saved": None,
        "profile_name": "Unnamed Profile"
    },
    "widgets": {
        "day_selector": {"day": "Mon", "tokens": []},
        "token_tracker": {"tokens": [], "notes": ""},
        "summary_card": {"climate": "", "world": "", "style": "", "scene": ""},
        "settings": {"accent": "Indigo", "density": "Comfortable"}
    }
}

def _ensure_state():
    if "bus" not in st.session_state:
        st.session_state.bus = json.loads(json.dumps(DEFAULT_STATE))  # deep copy

_ensure_state()

# ---------- Helpers ----------
def save_bundle() -> bytes:
    payload = st.session_state.bus
    payload["meta"]["last_saved"] = datetime.utcnow().isoformat() + "Z"
    return json.dumps(payload, indent=2).encode("utf-8")

def load_bundle(file):
    st.session_state.bus = json.loads(file.read().decode("utf-8"))
    st.success("State loaded. All widgets restored.")

def pill(label):
    st.markdown(
        f'<span style="display:inline-block;padding:4px 10px;border-radius:999px;'
        f'background:#eef; border:1px solid #ccd; margin-right:6px;">{label}</span>',
        unsafe_allow_html=True
    )

# ---------- Header Bar ----------
left, right = st.columns([1,1])
with left:
    st.title("A.R. Suite Launcher v1")
with right:
    c1, c2, c3 = st.columns([1,1,1])
    with c1:
        st.download_button("Save", data=save_bundle(), file_name="ar_suite_state.json", mime="application/json", use_container_width=True)
    with c2:
        uploaded = st.file_uploader("Load", type=["json"], label_visibility="collapsed")
        if uploaded is not None:
            load_bundle(uploaded)
    with c3:
        st.button("Export Snapshot", help="Future: export a combined PDF/Markdown of summary data.", use_container_width=True)

st.divider()

# ---------- Launcher Tiles ----------
st.subheader("Apps")
tiles = st.columns(3)

def tile(col, title, emoji, subtitle, status, link=None):
    with col:
        with st.container(border=True):
            st.markdown(f"### {emoji} {title}")
            st.caption(subtitle)
            st.markdown(f"**Status:** {status}")
            if link:
                st.link_button("Open App", link, use_container_width=True)
            else:
                st.button("Open App", disabled=True, use_container_width=True)
            st.write("")

summary = st.session_state.bus["widgets"]["summary_card"]
tracker = st.session_state.bus["widgets"]["token_tracker"]

tile(tiles[0], "A.R. Worldbuilder", "🌐",
     f"World: {summary.get('world') or '—'}",
     "Open deployed app.", link="https://arworldbuilderv2-av2s3qva5vvyzlmizuxq6a.streamlit.app")

tile(tiles[1], "Architectural Style Builder", "🏛️",
     f"Style Manifesto: {summary.get('style') or '—'}",
     "Open deployed app.", link="https://ar-architectural-style-builder-rz6fwkhthg3egruznjt7n6.streamlit.app")

tile(tiles[2], "A.R. Thoughts (Hex Cards)", "🧠",
     f"Entries: {len(tracker.get('tokens', []))}",
     "Open deployed app.", link="https://gopvytcpf6zd7vkayhwjmr.streamlit.app")

st.caption("Tip: Save/Load state here to move quickly between apps.")

st.divider()

# ---------- 4-Widget Shell (Testbed) ----------
st.subheader("Aujourd’Hui → The A.R. Suite Testbed")

w1, w2 = st.columns([1,1])
w3, w4 = st.columns([1,1])

# 1) Day Selector / Token Bar  (use radio for wider Streamlit compatibility)
with w1:
    with st.container(border=True):
        st.markdown("#### Day Selector / Token Bar")
        days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
        ds = st.session_state.bus["widgets"]["day_selector"]
        # segmented_control isn't available on all Streamlit versions; use radio with horizontal layout
        current_index = days.index(ds.get("day","Mon")) if ds.get("day","Mon") in days else 0
        day = st.radio("Day", days, index=current_index, horizontal=True)
        st.session_state.bus["widgets"]["day_selector"]["day"] = day

        token = st.text_input("Add token (short label)", placeholder="e.g., Climate, Style, Scene")
        add = st.button("Add Token")
        if add and token:
            st.session_state.bus["widgets"]["day_selector"]["tokens"].append(
                {"day": day, "label": token, "ts": datetime.utcnow().isoformat()+"Z"}
            )
        st.caption("Tokens represent quick context switches across apps.")

        todays = [t for t in st.session_state.bus["widgets"]["day_selector"]["tokens"] if t["day"]==day]
        st.write("Tokens today:")
        for t in todays[-10:]:
            pill(t["label"])

# 2) Token Tracker
with w2:
    with st.container(border=True):
        st.markdown("#### Token Tracker")
        tt = st.session_state.bus["widgets"]["token_tracker"]
        token_label = st.text_input("Token Label", value="")
        token_value = st.text_area("Notes", value=tt.get("notes",""))
        if st.button("Save Token Note"):
            if token_label:
                tt["tokens"].append({"label": token_label, "note": token_value, "day": st.session_state.bus['widgets']['day_selector']['day']})
                tt["notes"] = token_value
                st.success("Saved to local cache.")
        st.write(f"Cached tokens: {len(tt['tokens'])}")
        with st.expander("View cache"):
            st.json(tt)

# 3) Summary Card
with w3:
    with st.container(border=True):
        st.markdown("#### Summary Card")
        sc = st.session_state.bus["widgets"]["summary_card"]
        sc["climate"] = st.text_input("Climate Profile", value=sc.get("climate",""))
        sc["world"]   = st.text_input("World Name", value=sc.get("world",""))
        sc["style"]   = st.text_input("Style Manifesto Date", value=sc.get("style",""))
        sc["scene"]   = st.text_area("Scene Snapshot", value=sc.get("scene",""))
        st.info("This panel mimics a unified export payload assembled from multiple apps.")

# 4) Settings
with w4:
    with st.container(border=True):
        st.markdown("#### Settings")
        s = st.session_state.bus["widgets"]["settings"]
        s["accent"]  = st.selectbox("Accent", ["Indigo","Teal","Amber","Rose"], index=["Indigo","Teal","Amber","Rose"].index(s.get("accent","Indigo")))
        s["density"] = st.selectbox("Density", ["Comfortable","Compact"], index=["Comfortable","Compact"].index(s.get("density","Comfortable")))
        st.write("Profile Name")
        st.session_state.bus["meta"]["profile_name"] = st.text_input("", value=st.session_state.bus["meta"].get("profile_name","Unnamed Profile"), label_visibility="collapsed")

st.divider()

st.markdown("""
**How this works**
1. All four widgets write to `st.session_state.bus` (our data bus).
2. **Save** downloads a single JSON that contains everything.
3. **Load** restores all widget state instantly.
4. Use the tiles above to jump to each deployed tool.
""")
