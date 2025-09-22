import pandas as pd
import streamlit as st

@st.cache_data(show_spinner=False)
def load_data():
    # Read JSON Lines directly into a DataFrame
    df = pd.read_json(
        'CORD-19-research-challenge-metadata.json',
        lines=True   # important for JSON Lines
    )
    return df

df = load_data()
st.write("Data loaded successfully!")
st.dataframe(df.head())
