import streamlit as st
import json
from fetch_jobapi import fetch_jobs_data 
import pandas as pd
import datetime

st.set_page_config(
    page_title="Market & Competitor Dashboard",
    layout="wide"
)

# Load mock data directly / but needs uvicorn and streamlit app.py running
# @st.cache_data
# def load_data():
#     with open("mock_data.json", "r") as f:
#         return json.load(f)

# data = load_data()


# Load data from API
# @st.cache_data
# def load_data():
#     df = fetch_jobs_data()
#     if df is not None:
#         return df.to_dict('records')  # Convert DataFrame to list of dictionaries
#     else:
#         st.error("Failed to fetch data from API. Make sure the API is running!")
#         return []

# data = load_data()

@st.cache_data
def load_data():
    df = fetch_jobs_data()
    if df is not None:
        return df
    else:
        st.error("Failed to fetch data")
        return None
df=load_data()

df["posted_date"]= pd.to_datetime(df["posted_date"])


# Filters
st.sidebar.header("Filters")

#cities ko filter
cities = ["All"] + sorted(df["location"].unique().tolist())
selected_city = st.sidebar.selectbox("Select City",cities)

filtered_df= df
if selected_city != "All":
    filtered_df = df[df["location"] == selected_city]

#posted date Range filter
min_date = df["posted_date"].min()
max_date = df["posted_date"].max()

selected_date_range = st.sidebar.date_input(
    "Select Date Range",
    value = (min_date,max_date),# value le ka dekhi ka samma set garne vanera set garxa./ can be any range
    min_value = min_date,#min_value and max_values are possible minimum and maxim values user can take
    max_value = max_date
)

start_date, end_date = selected_date_range
filtered_df = filtered_df[
    (filtered_df["posted_date"] >= pd.to_datetime(start_date)) &
    (filtered_df["posted_date"] <= pd.to_datetime(end_date))
]

#technology filter 
all_tech = set()
for stack in df["tech_stack"]:
    all_tech.update(stack) # add each tech from the list

tech_option = ["All"] + sorted(all_tech)

selected_tech = st.sidebar.selectbox("Select Technology",tech_option)#sidebar selectbox

if selected_tech != "All":
    filtered_df = filtered_df[filtered_df["tech_stack"].apply(lambda techlist: selected_tech in techlist)]

#page 
st.title("📊 Market & Competitor Analysis Dashboard")
st.markdown("---")

st.sidebar.title("Marketto Analysis")
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    [
        "Market Overview",
        "Competitor Analysis",
        "Experience Needed",
        "Skill Visualization",
        "Histogram",
        "Course_fee",
        "Skill_growth"
    ]
)


if page == "Market Overview":
    from views.market import render_market
    render_market(filtered_df)

elif page == "Competitor Analysis":
    from views.competitors import render_competitors
    render_competitors(filtered_df)

elif page == "Experience Needed":
    from views.experience import render_experience_needed
    render_experience_needed(filtered_df)

elif page == "Skill Visualization":
    from views.visualization import render_visualization
    render_visualization(filtered_df)

elif page == "Histogram":
    from views.histogram import render_salary_distribution
    render_salary_distribution(filtered_df)

elif page == "Course_fee":
    from views.course_fee import render_course_competitors
    render_course_competitors()

elif page == "Skill_growth":
    from views.skill_growth import render_skill_growth
    render_skill_growth()
