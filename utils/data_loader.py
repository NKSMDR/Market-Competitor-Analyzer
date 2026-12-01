# # utils/data_loader.py

# import json
# import pandas as pd

# def load_job_data(file_path='data/growth_data.json'):

#     # Load JSON file
#     with open(file_path, 'r') as f:
#         data = json.load(f)
    
#     # Convert to DataFrame
#     df = pd.DataFrame(data)
    
#     # Convert posted_date to datetime
#     df['posted_date'] = pd.to_datetime(df['posted_date'])
    
#     # Add year-month column for grouping (e.g., "2025-10")
#     df['year_month'] = df['posted_date'].dt.strftime('%Y-%m')
    
#     return df


# def get_all_skills(df):

#     all_skills = []
#     for tech_list in df['tech_stack']:
#         all_skills.extend(tech_list)
    
#     return sorted(set(all_skills))

import json 
import pandas as pd

def load_job_data(file_path = 'data/growth_data.json'):
    with open(file_path , 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data)

    df['posted_date'] = pd.to_datetime(df['posted_date'])

    # df['year_month'] = df['posted_date'].dt.strftime('%Y-%m')
    df['year_month'] = df['posted_date'].dt.to_period('M')


    return df

def get_all_skills(df):
    all_skills = set()  # use a set to avoid duplicates immediately

    for tech_list in df['tech_stack']:
        all_skills.update(tech_list)  # add all skills from each row

    return sorted(all_skills)  # return alphabetical list
