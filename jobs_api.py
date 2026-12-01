from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Jobs API is running"}

@app.get("/jobs")
def get_jobs():
    with open("mock_data.json", "r") as f:
        data = json.load(f)
    return data