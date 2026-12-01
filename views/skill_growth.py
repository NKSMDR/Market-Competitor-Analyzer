# # views/skill_growth.py

# import streamlit as st
# import plotly.express as px
# from utils.data_loader import load_job_data, get_all_skills
# from utils.growth_calculator import calculate_skill_growth, get_all_skills_summary

# def render_skill_growth():

    
#     st.title("📈 Skill Growth Analysis")
#     st.write("Analyze month-over-month growth trends for different skills")
    
#     # Load data
#     df = load_job_data()
    
#     # Get list of all skills
#     all_skills = get_all_skills(df)
    
#     # Sidebar: Skill selector
#     st.sidebar.subheader("Filter Options")
#     selected_skill = st.sidebar.selectbox(
#         "Select a skill to analyze:",
#         options=all_skills,
#         index=all_skills.index('Python') if 'Python' in all_skills else 0
#     )
    
#     # Show selected skill info
#     st.subheader(f"Growth Analysis for: {selected_skill}")
    
#     # Calculate growth for selected skill
#     growth_df = calculate_skill_growth(df, selected_skill)
    
#     # Display metrics in columns
#     col1, col2, col3 = st.columns(3)
    
#     with col1:
#         total_jobs = growth_df['job_count'].sum()
#         st.metric("Total Jobs", total_jobs)
    
#     with col2:
#         latest_count = growth_df['job_count'].iloc[-1]
#         st.metric("Latest Month Count", int(latest_count))
    
#     with col3:
#         latest_growth = growth_df['growth_percent'].iloc[-1]
#         st.metric("Latest Growth %", f"{latest_growth}%")
    
#     # Line chart: Job count over time
#     st.subheader("📊 Job Count Over Time")
    
#     fig_line = px.line(
#         growth_df,
#         x='month',
#         y='job_count',
#         markers=True,
#         title=f"{selected_skill} - Monthly Job Postings"
#     )
    
#     fig_line.update_layout(
#         xaxis_title="Month",
#         yaxis_title="Number of Jobs",
#         hovermode='x unified'
#     )
    
#     st.plotly_chart(fig_line, use_container_width=True)
    
#     # Bar chart: Growth percentage
#     st.subheader("📈 Month-over-Month Growth %")
    
#     # Remove first month (has 0% growth)
#     growth_df_filtered = growth_df[growth_df['growth_percent'] != 0]
    
#     fig_bar = px.bar(
#         growth_df_filtered,
#         x='month',
#         y='growth_percent',
#         text='growth_percent',
#         title=f"{selected_skill} - Monthly Growth Rate",
#         color='growth_percent',
#         color_continuous_scale=['red', 'yellow', 'green']
#     )
    
#     fig_bar.update_layout(
#         xaxis_title="Month",
#         yaxis_title="Growth %",
#         showlegend=False
#     )
    
#     fig_bar.update_traces(texttemplate='%{text}%', textposition='outside')
    
#     st.plotly_chart(fig_bar, use_container_width=True)
    
#     # Data table
#     st.subheader("📋 Detailed Growth Data")
    
#     # Format the dataframe for display
#     display_df = growth_df.copy()
#     display_df['job_count'] = display_df['job_count'].astype(int)
#     display_df['previous_month_count'] = display_df['previous_month_count'].astype(int)
#     display_df['growth'] = display_df['growth'].astype(int)
#     display_df = display_df.rename(columns={
#         'month': 'Month',
#         'job_count': 'Job Count',
#         'previous_month_count': 'Previous Month',
#         'growth': 'Change',
#         'growth_percent': 'Growth %'
#     })
    
#     st.dataframe(display_df, use_container_width=True)
    
#     # Show all skills summary at bottom
#     st.subheader("🔍 All Skills Overview")
    
#     skills_summary = get_all_skills_summary(df)
    
#     fig_all = px.bar(
#         skills_summary.head(10),
#         x='skill',
#         y='total_jobs',
#         text='total_jobs',
#         title="Top 10 Skills by Total Job Count"
#     )
    
#     fig_all.update_layout(
#         xaxis_title="Skill",
#         yaxis_title="Total Jobs",
#         xaxis_tickangle=-45
#     )
    
#     fig_all.update_traces(textposition='outside')
    
#     st.plotly_chart(fig_all, use_container_width=True)
    
#     st.caption("📌 Tip: Use the sidebar to select different skills and see their growth trends!")

import streamlit as st
from utils.data_loader import load_job_data, get_all_skills
from utils.growth_calculator import calculate_skill_growth

def render_skill_growth():
    st.title("Scale Growth Analysis")
    st.write("helllo")

    df = load_job_data()

    st.subheader("Raw job data")
    st.dataframe(df,use_container_width=True)

    all_skills= get_all_skills(df)
    st.subheader("all available skills")
    #st.write(all_skills)

    st.sidebar.subheader("Filter Options")
    "Select a skill to anlayze:",
    options = all_skills,
    index = all_skills.index('Python') if 'Python' in all_skills else 0
    selected_skill = st.sidebar.selectbox("all skills",all_skills)
    st.write(f"Selected Skill :{selected_skill}")

    growth_df = calculate_skill_growth(df,selected_skill)

    st.subheader("Growth Data")
    st.dataframe(growth_df,use_container_width=True)
    st.line_chart(
    growth_df.set_index("year_month")[["job_count"]]
    #growth_df.set_index("year_month")[["job_count", "growth"]]
    )
    
                                                                                                                                                                                                                                                                                                                                         