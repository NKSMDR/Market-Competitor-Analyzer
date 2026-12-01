import streamlit as st
import pandas as pd

def render_experience_needed(filtered_df):
    df = filtered_df
    st.header("🏫 Experience needed")

   

    experience_summary = (
        df[["company", "experience_level"]].drop_duplicates()
    )

    st.subheader("Company Comparison for experience needed")
    st.dataframe(experience_summary)

