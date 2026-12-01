import json
import pandas as pd
import plotly.express as px
import streamlit as st

def render_visualization(filtered_df):
    df = filtered_df
    st.subheader("📊 Top 10 Requested Skills")


    df_exploded = df.explode("tech_stack").rename(columns={"tech_stack": "skill"})

    skill_counts = (
        df_exploded["skill"]
        .value_counts()
        .reset_index()
    )


    skill_counts.columns = ["skill", "job_count"]

    skill_counts = (skill_counts
    .sort_values(by="job_count", ascending=False)
    .head(10)
    )

   

    fig = px.bar(
        skill_counts,
        x="skill",
        y="job_count",
        text="job_count",
        title="Top Requested Skills"
    )
    fig.update_layout(
    xaxis_title="Skill",
    yaxis_title="Number of Job Listings",
    xaxis_tickangle=-45
    )

    fig.update_traces(textposition="outside")


#     fig.show() only when running normal python


    st.plotly_chart(fig, use_container_width=True)
    st.caption("Based on mock job listings. Each bar represents number of listings mentioning the skill.")

