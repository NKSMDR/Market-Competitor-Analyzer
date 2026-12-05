# Market Competitor Analyzer

A small dashboard I built for exploring job-market data. You can compare competitors and see which skills and how much experience job listings ask for.

## How it works

1. You pick your filters in the Streamlit dashboard.
2. The dashboard asks the FastAPI backend for the matching job data.
3. Pandas filters and prepares that data.
4. Streamlit shows it as tables and Plotly charts.

Docker Compose runs the backend and the dashboard as two separate containers and handles their networking and ports.

## Tech used

Python, Streamlit, FastAPI, Uvicorn, Pandas, Plotly, Requests, Docker, Docker Compose

## How to run

Make sure Docker Desktop is running, then:

```bash
git clone https://github.com/NKSMDR/Market-Competitor-Analyzer.git
cd Market-Competitor-Analyzer
docker compose -f compose.yaml up --build
```

Then open http://localhost:8501 to see the dashboard.

## Notes and limitations

- The job data is AI-generated sample data stored in JSON files, not live job listings, so the trends you see are not real market insights.
- I built it mainly to practice the full flow from API to dashboard and to learn Docker and Docker Compose.
