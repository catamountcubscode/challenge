# Catamount Cubs Code: the challenges

Welcome to Catamount Cubs Code, Vermont's High School AI Coding Challenge! Choose **one** of the five Vermont challenges below and build a website or app about it, with help from GitHub Copilot.

| # | Challenge | Folder |
|---|---|---|
| 1 | How Healthy Is Lake Champlain? | [`challenges/1-lake-champlain`](challenges/1-lake-champlain) |
| 2 | Which Rural Road Crossings Need a Closer Look? | [`challenges/2-rural-roads`](challenges/2-rural-roads) |
| 3 | How Do Vermont Rivers Rise and Fall? | [`challenges/3-rivers`](challenges/3-rivers) |
| 4 | How Is Vermont's Workforce Changing as Its Population Ages? | [`challenges/4-aging-workforce`](challenges/4-aging-workforce) |
| 5 | How Are Small Schools Changing? | [`challenges/5-small-schools`](challenges/5-small-schools) |

Each folder has:

- `README.md`: the challenge, what the data means, and its sources
- a CSV file: the data you'll use
- `app.py`: a small starter app that already loads the data and draws one chart

## Get started

1. Open a challenge folder and read its `README.md`.
2. Run its starter app. In the terminal, type (for example):
   ```
   streamlit run challenges/1-lake-champlain/app.py
   ```
   Your app opens in a new browser tab. If your browser blocks the tab, click **Retry**. Press **Ctrl+C** in the terminal to stop it.
3. Open **Copilot Chat** and describe what you want to build. Name your CSV file, and ask for one small change at a time.
4. Run your app after every change, and check a few results against the CSV.

## What's already installed

Your codespace runs **Python 3.12** with these packages ready to use. You don't need all of them; most apps use pandas, Plotly and Streamlit.

| Package | What it does | How you start using it |
|---|---|---|
| [pandas](https://pandas.pydata.org/docs/getting_started/index.html) | Loads a CSV into a table (a "DataFrame") that you can filter, sort, group and summarize | `import pandas as pd` then `df = pd.read_csv("your_file.csv")` |
| [NumPy](https://numpy.org/doc/stable/user/absolute_beginners.html) | Fast math on lists of numbers: averages, rounding, percentages. pandas uses it behind the scenes | `import numpy as np` then `np.mean(df["column"])` |
| [Plotly](https://plotly.com/python/plotly-express/) | Interactive charts: line, bar, scatter and maps that visitors can hover over and zoom | `import plotly.express as px` then `px.line(df, x="year", y="column")` |
| [Matplotlib](https://matplotlib.org/stable/users/getting_started/) | Classic still charts, if you prefer them to Plotly | `import matplotlib.pyplot as plt` |
| [Streamlit](https://docs.streamlit.io/get-started) | Turns a Python file into a web app with titles, charts, tables, dropdowns and sliders, with no web design needed | `import streamlit as st` then run `streamlit run app.py` |
| [Folium](https://python-visualization.github.io/folium/latest/getting_started.html) | Interactive maps with markers and colored areas | `import folium` |
| [streamlit-folium](https://folium.streamlit.app/) | Shows a Folium map inside a Streamlit app | `from streamlit_folium import st_folium` then `st_folium(your_map)` |

The starter `app.py` in each challenge folder already uses pandas, Plotly and Streamlit, so it's a good example to copy from. You can also ask Copilot Chat, "How do I use Plotly to make a bar chart of this data?"

### Installing another package

If you need something that isn't listed, install it in the terminal. For example, to add seaborn:

```
pip install --user seaborn
```

Then `import` it in your code and rerun your app. Stop the app first with **Ctrl+C**, then start it again with `streamlit run`. To see everything installed, run `pip list`. Packages you install stay in your codespace for the rest of the event. If you add a package, credit it in your challenge folder's `README.md`.

## Before 5:10 p.m.

- Keep your app running, and be ready to show it to the professors.
- Be ready to explain who your app helps, how it works, and how you checked your results.

## Rules in short

- Use only the AI tools in this codespace for coding. Searching the web to learn about your topic is fine.
- Build your project here, during the challenge. The starter code is yours to use and change.
- Credit any outside data or packages you add in your challenge folder's `README.md`.
- Some values in the datasets are estimates; your challenge's `README.md` says which. Don't present them as exact measurements.

## How projects are judged

| Criterion | What judges look for |
|---|---|
| Creativity | An interesting question or way to explore your issue, and thoughtful visuals or explanations |
| Technical | It works in the demo, uses the data, and visitors can understand its labels, units and results |
| Impact | It helps a real Vermont audience, and you can explain how AI helped and how you checked your results |

Have fun, and good luck!
