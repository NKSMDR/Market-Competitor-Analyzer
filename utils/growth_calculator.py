# # utils/growth_calculator.py

# import pandas as pd

# def calculate_skill_growth(df, skill):
    
#     # Step 1: Explode tech_stack (same as your old code!)
#     df_exploded = df.explode('tech_stack')
    
#     # Step 2: Filter only jobs that have this skill
#     df_skill = df_exploded[df_exploded['tech_stack'] == skill]
    
#     # Step 3: Count how many jobs per month
#     monthly_counts = df_skill.groupby('year_month').size().reset_index()
#     monthly_counts.columns = ['month', 'job_count']
    
#     # Step 4: Sort by month
#     monthly_counts = monthly_counts.sort_values('month')
    
#     # Step 5: Calculate growth from previous month
#     monthly_counts['previous_month_count'] = monthly_counts['job_count'].shift(1)
#     monthly_counts['growth'] = monthly_counts['job_count'] - monthly_counts['previous_month_count']
    
#     # Step 6: Calculate growth percentage
#     monthly_counts['growth_percent'] = (monthly_counts['growth'] / monthly_counts['previous_month_count'] * 100).round(1)
    
#     # Step 7: Fill NaN values with 0 (for the first month)
#     monthly_counts = monthly_counts.fillna(0)
    
#     return monthly_counts


# def get_all_skills_summary(df):

#     # Explode tech_stack
#     df_exploded = df.explode('tech_stack')
    
#     # Count each skill
#     skill_counts = df_exploded['tech_stack'].value_counts().reset_index()
#     skill_counts.columns = ['skill', 'total_jobs']
    
#     return skill_counts

import pandas as pd

def calculate_skill_growth(df,skill):
    df= df.copy()

    df_exploded = df.explode('tech_stack')

    df_skill = df_exploded[df_exploded['tech_stack']==skill]

    monthly_counts =  df_skill.groupby('year_month').size().reset_index(name= 'job_count')
    monthly_counts = monthly_counts.sort_values('year_month')

        # Add previous month count
    monthly_counts['previous_month_count'] = monthly_counts['job_count'].shift(1)

    # Calculate absolute growth
    monthly_counts['growth'] = monthly_counts['job_count'] - monthly_counts['previous_month_count']

    # Calculate growth percentage
    monthly_counts['growth_percent'] = (
        monthly_counts['growth'] / monthly_counts['previous_month_count'] * 100
    ).round(1)

    # Fill NaN values for the first month
    monthly_counts = monthly_counts.fillna(0)

    return monthly_counts

