import pandas as pd
import streamlit as st
import os

st.title("Retail OCR Analytics Dashboard")

folder = "extracted_data"

files = [f for f in os.listdir(folder) if f.endswith(".csv")]

if files:
    selected_file = st.selectbox("Select Extracted File", files)

    df = pd.read_csv(os.path.join(folder, selected_file))

    st.write(df)

    st.metric(
        "Total Extracted Entries",
        len(df)
    )
else:
    st.warning("No extracted data found.")