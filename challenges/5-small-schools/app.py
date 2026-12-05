"""Starter app: How Are Small Schools Changing?

Run it:  streamlit run challenges/5-small-schools/app.py
Then ask Copilot Chat to help you build on it.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path(__file__).parent / "05_small_school_enrollment_2015_2025.csv"
df = pd.read_csv(DATA)

st.title("How Are Small Schools Changing?")
st.write("Fall enrollment at 134 small Vermont public schools, 2014-15 to 2024-25.")

county = st.selectbox("County", ["All counties"] + sorted(df["county"].unique()))
shown = df if county == "All counties" else df[df["county"] == county]
yearly = shown.groupby("school_year", as_index=False)["total_k_12_students"].sum()
st.plotly_chart(px.line(yearly, x="school_year", y="total_k_12_students", markers=True,
                        labels={"school_year": "School year", "total_k_12_students": "Students (K-12)"},
                        title=f"Total enrollment, {county.lower() if county == 'All counties' else county + ' County'}"))

st.subheader("The data")
st.dataframe(df)

# Your turn: what would help a family, a teacher or a town understand these changes?
# Ideas to ask Copilot: let people pick a school, compare grade groups,
# or find the schools that changed the most.
