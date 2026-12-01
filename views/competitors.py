import streamlit as st
import pandas as pd

def render_competitors(filtered_df):
    df = filtered_df
    st.header("🏫 Competitor Analysis")

   

    company_summary = (
        df.groupby("company")
        .agg(
            total_jobs=("job_id", "count"),
            avg_salary_lpa=("salary_lpa", "mean")
        )
        .reset_index()
    )

    st.subheader("Company Comparison")
    st.dataframe(company_summary)

    st.write("Index:", company_summary.index)
    st.write("Columns:", company_summary.columns)

