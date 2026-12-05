"""Starter app: Which Rural Road Crossings Need a Closer Look?

Run it:  streamlit run challenges/2-rural-roads/app.py
Then ask Copilot Chat to help you build on it.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path(__file__).parent / "02_rural_roads_bridges_culverts_2020_2026.csv"
df = pd.read_csv(DATA)

st.title("Which Rural Road Crossings Need a Closer Look?")
st.write("Bridges and culverts rated Fair or worse in 110 rural Vermont towns, inventoried 2020 to 2026.")

conditions = st.multiselect("Conditions to show", ["Fair", "Poor", "Critical", "Urgent", "Closed"],
                            default=["Critical", "Urgent", "Closed"])
shown = df[df["condition_summary"].isin(conditions)]
fig = px.scatter_map(shown, lat="latitude", lon="longitude", color="condition_summary",
                     hover_name="road_name", hover_data=["town", "structure_type", "material"],
                     zoom=6.3, height=600, map_style="open-street-map")
st.plotly_chart(fig)
st.write(f"{len(shown)} crossings shown.")

st.subheader("The data")
st.dataframe(df)

# Your turn: who is your app for, and what should it help them decide?
# Ideas to ask Copilot: let people pick a town, count crossings by condition,
# or compare materials.
