import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import random

st.set_page_config(page_title="Solar System HQ", page_icon="🪐", layout="wide")

# --- Data ---
planets = pd.DataFrame({
    "Planet": ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"],
    "Distance from Sun (M km)": [58, 108, 150, 228, 778, 1427, 2871, 4497],
    "Diameter (km)": [4879, 12104, 12756, 6792, 142984, 120536, 51118, 49528],
    "Moons": [0, 0, 1, 2, 95, 146, 28, 16],
    "Avg Temp (°C)": [167, 464, 15, -65, -110, -140, -195, -200],
    "Day Length (hours)": [4222, 2802, 24, 25, 10, 11, 17, 16],
    "Color": ["#b0b0b0", "#e8cda0", "#4da6ff", "#c1440e", "#c88b3a", "#e8d191", "#b2e0e8", "#4b70dd"],
    "Fun Fact": [
        "A year on Mercury is just 88 Earth days!",
        "Venus spins backwards compared to most planets.",
        "Earth is the only planet not named after a god.",
        "Mars has the tallest volcano in the solar system: Olympus Mons.",
        "Jupiter's Great Red Spot is bigger than Earth!",
        "Saturn would float in water — it's less dense than water!",
        "Uranus rotates on its side like a rolling ball.",
        "Winds on Neptune reach 1,200 mph!",
    ],
})

# --- Header ---
st.markdown('<h1 style="font-size: 24px;">🪐 Solar System HQ</h1>', unsafe_allow_html=True)
st.markdown('<p style="font-size: 21px; color: gray;">A totally canned, zero-network-calls tour of our cosmic neighborhood</p>', unsafe_allow_html=True)

# --- Sidebar ---
st.sidebar.header("Pick a planet")
selected = st.sidebar.selectbox("Planet", planets["Planet"], label_visibility="collapsed")
info = planets[planets["Planet"] == selected].iloc[0]

st.sidebar.markdown("---")
st.sidebar.metric("Diameter", f"{info['Diameter (km)']:,} km")
st.sidebar.metric("Moons", info["Moons"])
st.sidebar.metric("Avg Temp", f"{info['Avg Temp (°C)']}°C")
st.sidebar.metric("Day Length", f"{info['Day Length (hours)']} hrs")
st.sidebar.markdown(f"**Fun fact:** {info['Fun Fact']}")

# --- Charts ---
col1, col2 = st.columns(2)

with col1:
    fig = px.scatter(
        planets,
        x="Distance from Sun (M km)",
        y="Diameter (km)",
        size="Diameter (km)",
        color="Planet",
        color_discrete_sequence=planets["Color"].tolist(),
        hover_data=["Moons", "Avg Temp (°C)"],
        title="Size vs Distance from Sun",
        size_max=60,
    )
    fig.update_layout(showlegend=False, template="plotly_dark", height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig2 = px.bar(
        planets,
        x="Planet",
        y="Moons",
        color="Planet",
        color_discrete_sequence=planets["Color"].tolist(),
        title="Moon Count Showdown",
    )
    fig2.update_layout(showlegend=False, template="plotly_dark", height=400)
    st.plotly_chart(fig2, use_container_width=True)

# --- Temperature gauge ---
st.subheader(f"🌡️ {selected} Temperature Check")
fig3 = go.Figure(go.Indicator(
    mode="gauge+number",
    value=info["Avg Temp (°C)"],
    number={"suffix": "°C"},
    gauge={
        "axis": {"range": [-220, 500]},
        "bar": {"color": info["Color"]},
        "steps": [
            {"range": [-220, -50], "color": "#2b4c7e"},
            {"range": [-50, 50], "color": "#3a7d44"},
            {"range": [50, 500], "color": "#c0392b"},
        ],
    },
    title={"text": f"Average Surface Temperature"},
))
fig3.update_layout(template="plotly_dark", height=300)
st.plotly_chart(fig3, use_container_width=True)

# --- Ranking table ---
st.subheader("📊 Full Roster")
st.dataframe(
    planets[["Planet", "Distance from Sun (M km)", "Diameter (km)", "Moons", "Avg Temp (°C)", "Day Length (hours)"]],
    use_container_width=True,
    hide_index=True,
)
