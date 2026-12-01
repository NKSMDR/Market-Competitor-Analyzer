# Market Competitor Analyzer

A Python-based dashboard for exploring job market trends, comparing competitors, and analyzing the skills and experience required across job listings.

## Features

- **Market Overview:** Explore job listing data and analyze market trends.
- **Competitor Analysis:** Compare job listings across selected companies or competitors.
- **Experience Analysis:** Examine experience requirements in job postings.
- **Skill Visualization:** Explore the skills requested in job listings.
- **Course Fee Analysis:** Visualize course fee data.
- **Skill Growth Analysis:** Explore changes in skill demand over time.
- **Interactive Charts:** Use Plotly visualizations to understand patterns in the data.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Streamlit | Interactive dashboard |
| FastAPI | Local API for job data |
| Pandas | Data processing and analysis |
| Plotly | Interactive visualizations |
| Requests | API communication |

## Project Structure

```text
Market-Competitor-Analyzer/
├── app.py
├── jobs_api.py
├── fetch_jobapi.py
├── coursefee.py
├── mock_data.json
├── course_fee_data.json
├── requirements.txt
├── data/
│   └── growth_data.json
├── utils/
│   ├── data_loader.py
│   └── growth_calculator.py
└── views/
    ├── competitors.py
    ├── course_fee.py
    ├── experience.py
    ├── histogram.py
    ├── market.py
    ├── skill_growth.py
    └── visualization.py
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/NKSMDR/Market-Competitor-Analyzer.git
cd Market-Competitor-Analyzer
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI server

Open a terminal and run:

```bash
uvicorn jobs_api:app --reload
```

The API will be available at:

`http://localhost:8000`

### 5. Start the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Data

The project currently uses local JSON datasets and sample course fee data. Job listings are served through the local FastAPI application; this version does not perform live job scraping.

## License

Not specified.