import streamlit as st
import pandas as pd

def render_market(filtered_df):
    df = filtered_df
    st.header("📈 Market Overview")

    

    st.subheader("Quick Stats")
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Jobs", len(df))

    with col2:
        st.metric("Average Salary (LPA)", round(df["salary_lpa"].mean(), 1))

    st.markdown("---")
    st.subheader("Job Listings (Mock Data)")
    st.dataframe(df)
