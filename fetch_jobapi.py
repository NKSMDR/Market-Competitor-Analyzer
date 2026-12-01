import requests
import pandas as pd

def fetch_jobs_data():
    """
    Fetch job data from the API
    """
    url = "http://localhost:8000/jobs"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data)
        return df
    else:
        print("Failed to fetch data:", response.status_code)
        return None


# Test the function
if __name__ == "__main__":
    df = fetch_jobs_data()
    if df is not None:
        print("Data fetched successfully!")
        print(df.head())