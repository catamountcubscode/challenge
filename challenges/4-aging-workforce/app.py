"""Starter app: How Is Vermont's Workforce Changing as Its Population Ages?

Run it:  streamlit run challenges/4-aging-workforce/app.py
Then ask Copilot Chat to help you build on it.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path(__file__).parent / "04_aging_population_employment_2010_2024_acs5.csv"
df = pd.read_csv(DATA)

st.title("How Is Vermont's Workforce Changing as Its Population Ages?")
st.write("People and employment by age band in Vermont's 14 counties, across three five-year periods.")

county = st.selectbox("County", sorted(df["county"].unique()))
shown = df[df["county"] == county]
fig = px.bar(shown, x="age_band", y="population_in_age_band", color="acs_period", barmode="group",
             labels={"age_band": "Age band", "population_in_age_band": "People", "acs_period": "Period"},
             title=f"People in each age band, {county}")
st.plotly_chart(fig)

st.subheader("The data")
st.dataframe(df)

# Your turn: who needs to understand this change, and why?
# Ideas to ask Copilot: chart the percent employed by age band,
# or compare how many people are 65 and older across counties.
