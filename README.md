# Job Listing Analyzer

An automated data pipeline and interactive dashboard that collects job listings from the **Arbeitnow Job Board API**, cleans and deduplicates records, extracts technical skills, stores new listings in SQLite, and presents job-market insights using Streamlit and Plotly.

> **Data-source note:** This project currently uses the Arbeitnow API, which primarily covers Germany and Europe. It is a useful learning source, but it should not be treated as a representative source for Mumbai or India-wide vacancies. Add other job sources only through permitted APIs, feeds, or collection methods that comply with their terms.

## Features

- Collects job listings from up to three API pages
- Extracts job title, company, location, description, tags, remote status, URL, and timestamps
- Removes records with missing titles and duplicate listings
- Detects technical skills from job descriptions and tags
- Calculates the number of detected skills per job
- Stores only newly discovered job URLs in SQLite
- Exports the complete database to a CSV report
- Provides dashboard KPIs, location filtering, skill charts, searchable listings, and CSV downloads

## Project Flow Diagram

![Job Listing Analyzer pipeline flow]<img width="1035" height="569" alt="image" src="https://github.com/user-attachments/assets/fe071bc0-17bb-45b9-806c-714921d5f63a" />


The pipeline follows these stages:

1. **Collect:** `scraper.py` requests job data from the Arbeitnow API.
2. **Clean and analyze:** `analyzer.py` removes invalid and duplicate records and extracts skills.
3. **Compare:** `main.py` checks collected job URLs against existing database records.
4. **Store:** New records are inserted into `jobs.db`.
5. **Report:** The full database is exported to `reports/jobs_report.csv`.
6. **Visualize:** `app.py` loads SQLite data and displays the interactive dashboard.

## System Workflow

```mermaid
flowchart LR
    A[Arbeitnow Job API] -->|HTTP JSON| B[scraper.py]
    B --> C[Raw pandas DataFrame]
    C --> D[analyzer.py]
    D --> E[Clean records and extract skills]
    E --> F[main.py: check existing URLs]
    F --> G[(SQLite jobs.db)]
    G --> H[reports/jobs_report.csv]
    G --> I[app.py]
    I --> J[Streamlit + Plotly Dashboard]
```

## Project Structure

```text
Job-Listing-Analyzer/
├── app.py
├── main.py
├── scraper.py
├── analyzer.py
├── database.py
├── requirements.txt
├── jobs.db                  # Generated when pipeline runs
├── jobs.csv                 # Optional raw scraper export
├── reports/
│   └── jobs_report.csv      # Generated report
├── docs/
│   └── images/
│       ├── pipeline-flow.png
│       ├── dashboard-overview.png   # Add your screenshot
│       └── job-listings.png         # Add your screenshot
└── README.md
```

## Requirements

- Python 3.10 or newer
- Internet connection to access the API
- Windows, macOS, or Linux
- Recommended: Python virtual environment

Main packages:

- `requests`
- `pandas`
- `beautifulsoup4`
- `streamlit`
- `plotly`
- `schedule`
- `python-dotenv`
- `playwright`

Only packages imported by the modules you actually run are required. If BeautifulSoup, Playwright, scheduling, or email notification modules are not yet implemented, they can be removed from `requirements.txt` until those features are added.

## Installation

### Windows PowerShell

```powershell
git clone YOUR_REPOSITORY_URL
cd Job-Listing-Analyzer

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the Pipeline

Collect, clean, analyze, store, and export job listings:

```powershell
python main.py
```

Expected generated files:

- `jobs.db`
- `reports/jobs_report.csv`

The number of records depends on the live API response and the number of unique listings available.

## Run the Dashboard

```powershell
streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

Run `python main.py` first if the dashboard reports that no jobs are available.

## Dashboard Output

This section is reserved for screenshots of the **actual output from your local application**. After running the pipeline and dashboard, save screenshots in `docs/images/` using the filenames below. The placeholders are intentionally not fabricated screenshots.

### 1. Dashboard Overview

![Dashboard overview](docs/images/dashboard-overview.png)

*Add a screenshot showing the dashboard title, KPI cards, filters, and charts.*

### 2. Job Listings Table

![Job listings table](docs/images/job-listings.png)

*Add a screenshot showing job titles, companies, locations, extracted skills, and application links.*

### 3. CSV Report

Add a screenshot of `reports/jobs_report.csv` opened in Excel or another spreadsheet application.

## Database Schema

The `jobs` table stores the following fields:

| Column | Description |
|---|---|
| `id` | SQLite primary key |
| `job_title` | Job title |
| `company` | Hiring company |
| `location` | Job location |
| `description` | Job description |
| `tags` | API-provided tags |
| `remote` | Remote-work indicator |
| `job_url` | Listing URL; unique constraint |
| `created_at` | Job creation timestamp |
| `source` | Source name |
| `scraped_at` | Collection timestamp |
| `skills` | Comma-separated extracted skills |
| `skill_count` | Number of detected skills |

## Configuration

- API endpoint and page limit: `scraper.py`
- Default page limit: 3
- Database filename: `jobs.db`
- Report destination: `reports/jobs_report.csv`
- Dashboard cache duration: 60 seconds, as configured in `app.py`

## Troubleshooting

### `ModuleNotFoundError`

Activate the virtual environment and reinstall dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### API request fails

Check internet connectivity, the API endpoint, and the response status. The API may be temporarily unavailable or its response structure may change.

### Dashboard shows no jobs

Run the pipeline first:

```powershell
python main.py
```

Then refresh the Streamlit dashboard.

### SQLite cannot store a Python list

Convert extracted skills to comma-separated text before inserting them into SQLite:

```python
df["skills"] = df["skills"].apply(lambda items: ", ".join(items))
```

### Duplicate URL insertion error

Keep a `UNIQUE` constraint on `job_url` and use an insert strategy such as `INSERT OR IGNORE` to safely skip existing URLs.

## Future Improvements

- Add additional permitted job APIs and feeds
- Add India- and Mumbai-focused job sources
- Add filters for experience, remote status, and date posted
- Build a configurable skill dictionary
- Add job matching scores based on a user's skills
- Add automated tests with `pytest`
- Add email alerts for newly discovered matching jobs
- Add scheduled execution using Windows Task Scheduler
- Deploy the dashboard and pipeline using Docker and a cloud platform

## Responsible Data Collection

Use official APIs, public feeds, or sources that explicitly permit your intended collection. Respect each source's terms, rate limits, robots directives where applicable, and privacy requirements. Do not bypass authentication, access controls, CAPTCHAs, or technical restrictions.

