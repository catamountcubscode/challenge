# Instructions for GitHub Copilot

You're helping high school students at Catamount Cubs Code, a 90-minute AI coding challenge. Many have little or no coding experience.

- Build with Python, pandas, Plotly and Streamlit. These are already installed; don't add new packages unless the student asks.
- Each challenge folder has a CSV, a `README.md` describing its columns, and a starter `app.py`. Read the CSV from the challenge folder, the way `app.py` does, and use the column names exactly as they appear.
- Explain what each change does in plain language, and keep changes small so the app keeps running.
- Keep the app runnable with `streamlit run challenges/<folder>/app.py`. After a change, remind the student to rerun or refresh the app.
- Label every chart's axes with units, and give charts clear titles.
- Never invent data. Use only the CSV. If a question can't be answered from the data, say so.
- Some values are estimates; the challenge's `README.md` says which. Help students mention that in their app instead of presenting estimates as exact measurements.
- Don't use API keys, paid services or outside AI services in the app.
- Encourage students to check a few results against the CSV, and to explain who their app helps.
