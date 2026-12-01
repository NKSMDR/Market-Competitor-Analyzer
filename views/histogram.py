import pandas as pd
import plotly.express as px
import streamlit as st

def render_salary_distribution(filtered_df):
    df = filtered_df
    st.subheader("💰 Salary Distribution (LPA)")



    df["salary_lpa"] = pd.to_numeric(df["salary_lpa"], errors="coerce")
    df = df.dropna(subset=["salary_lpa"])

    fig = px.histogram(
        df,
        x="salary_lpa",
        nbins=10,
        title="Salary Distribution Across Job Listings",
        labels={"salary_lpa": "Salary (LPA)"}
    )

    fig1 = px.box(
    df,
    x="job_title",
        y="salary_lpa"
    )


    st.plotly_chart(fig, use_container_width=True)
    st.caption("Shows how salaries are distributed across job listings.")

    st.plotly_chart(fig1, use_container_width=True)
