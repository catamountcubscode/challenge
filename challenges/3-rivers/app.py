"""Starter app: How Do Vermont Rivers Rise and Fall?

Run it:  streamlit run challenges/3-rivers/app.py
Then ask Copilot Chat to help you build on it.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path(__file__).parent / "03_vermont_river_high_water_2023_2026.csv"
df = pd.read_csv(DATA)
df["time"] = pd.to_datetime(df["reading_time_local"].str.replace(" EDT", ""))

st.title("How Do Vermont Rivers Rise and Fall?")
st.write("Fifteen days around each summer's highest water, at four river gauges, 2023 to 2026.")

river = st.selectbox("River", sorted(df["river"].unique()))
year = st.selectbox("Summer", sorted(df["summer_year"].unique()))
shown = df[(df["river"] == river) & (df["summer_year"] == year)]
fig = px.line(shown, x="time", y="gage_height_ft",
              labels={"time": "Date", "gage_height_ft": "Water level (feet)"},
              title=f"{river}, summer {year}")
fig.add_hline(y=shown["flood_stage_ft"].iloc[0], line_dash="dash", annotation_text="Flood stage")
st.plotly_chart(fig)

st.subheader("The data")
st.dataframe(df.drop(columns="time"))

# Your turn: what should a Vermonter learn from your app?
# Ideas to ask Copilot: count the hours each river spent above flood stage,
# compare the four rivers in one summer, or show streamflow too.
