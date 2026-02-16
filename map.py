import streamlit as st
import plotly.express as px
import pandas as pd
import json
import os
from streamlit_quill import st_quill

st.set_page_config(page_title="Molang Study Village", layout="wide")

df = px.data.gapminder().query("year == 2007")

# ==============================
# STORAGE
# ==============================
NOTES_FILE = "notes.json"

if not os.path.exists(NOTES_FILE):
    with open(NOTES_FILE, "w") as f:
        json.dump({}, f)

def load_notes():
    with open(NOTES_FILE, "r") as f:
        return json.load(f)

def save_notes(data):
    with open(NOTES_FILE, "w") as f:
        json.dump(data, f, indent=4)

notes_data = load_notes()

# ==============================
# SIDEBAR (FIXED LABEL ISSUE)
# ==============================
st.sidebar.markdown("## 🌍 Select Country")
country_list = sorted(df["country"].unique())

selected_country = st.sidebar.selectbox(
    "Select Country",
    country_list,
    label_visibility="collapsed"
)

st.sidebar.markdown("## 📚 Topic")

topic = st.sidebar.radio(
    "Select Topic",
    ["History", "Economy", "Geography"],
    label_visibility="collapsed"
)

note_key = f"{selected_country}_{topic}"

if note_key not in notes_data:
    notes_data[note_key] = ""

# ==============================
# TOPIC STYLE
# ==============================
if topic == "History":
    bg_color = "#FADDE6"
    mascot = "🐰"
elif topic == "Economy":
    bg_color = "#FFF4B0"
    mascot = "🐻"
else:
    bg_color = "#CDEFFF"
    mascot = "🐥"

# ==============================
# GLOBAL STYLE
# ==============================
st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'Fredoka', sans-serif;
}}

.stApp {{
    background-color: #FAFAF7;
    background-image: radial-gradient(#F8C8DC 1px, transparent 1px);
    background-size: 22px 22px;
}}

/* SIDEBAR */
section[data-testid="stSidebar"] {{
    background-color: #EAF7F3 !important;
    border-right: 6px solid #6B3E2E;
    padding-top: 30px;
}}

section[data-testid="stSidebar"] > div {{
    padding-left: 20px;
    padding-right: 20px;
}}

section[data-testid="stSidebar"] .stSelectbox > div > div {{
    border-radius: 15px !important;
    border: 3px solid #6B3E2E !important;
}}

section[data-testid="stSidebar"] input[type="radio"] {{
    accent-color: #FF8BA7;
}}

/* MAIN PANELS */
.comic-panel {{
    background: {bg_color};
    padding: 20px;
    border-radius: 28px;
    border: 4px solid #6B3E2E;
    box-shadow: 5px 5px 0px #E6CFC3;
    margin-bottom: 20px;
}}

.small-header {{
    background: {bg_color};
    padding: 15px;
    border-radius: 28px;
    border: 4px solid #6B3E2E;
    box-shadow: 5px 5px 0px #E6CFC3;
    text-align: center;
    margin-bottom: 25px;
}}

.ql-toolbar {{
    border-radius: 15px 15px 0 0 !important;
    border: 2px solid #6B3E2E !important;
}}

.ql-container {{
    border-radius: 0 0 15px 15px !important;
    border: 2px solid #6B3E2E !important;
    min-height: 200px !important;
}}

.stButton>button {{
    background-color: #FF8BA7;
    color: white;
    border-radius: 20px;
    padding: 6px 16px;
    border: 3px solid #6B3E2E;
    font-weight: bold;
}}

h1 {{
    text-align:center;
    color:#6B3E2E;
}}

</style>
""", unsafe_allow_html=True)

# ==============================
# TITLE
# ==============================
st.markdown("<h1>🐰 MOLANG STUDY VILLAGE 🐥</h1>", unsafe_allow_html=True)

# ==============================
# HEADER
# ==============================
st.markdown(f"""
<div class="small-header">
<h2>{mascot} {topic} Time!</h2>
<p>Studying {selected_country} in cute mode ✨</p>
</div>
""", unsafe_allow_html=True)

# ==============================
# GRID
# ==============================
col1, col2 = st.columns([1, 1.2])

# ==============================
# MAP
# ==============================
with col1:
    st.markdown(f"<div class='comic-panel'><h3>🗺 {selected_country}</h3>", unsafe_allow_html=True)

    df["color"] = "lightgrey"
    df.loc[df["country"] == selected_country, "color"] = "#FF8BA7"

    fig_map = px.choropleth(
        df,
        locations="iso_alpha",
        color="color",
        hover_name="country",
        color_discrete_map="identity",
        height=300
    )

    fig_map.update_layout(
        showlegend=False,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    fig_map.update_geos(showcoastlines=False, showframe=False)

    st.plotly_chart(fig_map, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ==============================
# NOTES (SAVE FIXED)
# ==============================
with col2:
    st.markdown(f"<div class='comic-panel'><h3>📝 {topic} Notes</h3>", unsafe_allow_html=True)

    content = st_quill(
        value=notes_data[note_key],
        html=True,
        key=note_key,
    )

    if st.button("💾 Save"):
        if content:
            notes_data[note_key] = content
            save_notes(notes_data)
            st.success("Saved ✨")
        else:
            st.warning("Nothing to save!")

    st.markdown("</div>", unsafe_allow_html=True)
