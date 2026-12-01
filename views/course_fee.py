import streamlit as st
import pandas as pd
from coursefee import course_fee_data

def render_course_competitors():
    st.title("📊 Course Fee Competitor Analysis")
    
    df = pd.DataFrame(course_fee_data)

    # Filters
    selected_course = st.selectbox("Select Course", ["All"] + sorted(df["course"].unique()))
    selected_duration = st.selectbox("Select Duration (months)", ["All"] + sorted(df["duration_months"].unique()))

    # Apply filters
    filtered_df = df.copy()
    if selected_course != "All":
        filtered_df = filtered_df[filtered_df["course"] == selected_course]
    if selected_duration != "All":
        filtered_df = filtered_df[filtered_df["duration_months"] == selected_duration]

    # Show data
    st.dataframe(filtered_df, use_container_width=True)

    # Show chart
    if selected_course != "All":
        st.subheader("Fee Comparison")
        st.bar_chart(filtered_df.set_index("institute")["fees"])
    else:
        st.subheader("Average Fees by Institute (All Courses)")
        avg_fees = filtered_df.groupby("institute")["fees"].mean()
        st.bar_chart(avg_fees)