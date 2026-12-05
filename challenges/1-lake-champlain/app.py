"""Starter app: How Healthy Is Lake Champlain?

Run it:  streamlit run challenges/1-lake-champlain/app.py
Then ask Copilot Chat to help you build on it.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path(__file__).parent / "01_lake_champlain_water_quality_2010_2020.csv"
df = pd.read_csv(DATA)

st.title("How Healthy Is Lake Champlain?")
st.write("Monthly averages from 15 monitoring stations, May through October, 2010 to 2020.")

station = st.selectbox("Monitoring station", sorted(df["station_name"].unique()))
yearly = df[df["station_name"] == station].groupby("year", as_index=False)["chloride_mg_per_l"].mean()
st.plotly_chart(px.line(yearly, x="year", y="chloride_mg_per_l", markers=True,
                        labels={"year": "Year", "chloride_mg_per_l": "Chloride (mg/L)"},
                        title=f"Average chloride at {station}"))

st.subheader("The data")
st.dataframe(df)

# Your turn: what question will your app answer, and for whom?
# Ideas to ask Copilot: compare algae (chlorophyll_a_ug_per_l) across stations on a chart,
# show how oxygen changes through the summer, or explain what each measurement means.
