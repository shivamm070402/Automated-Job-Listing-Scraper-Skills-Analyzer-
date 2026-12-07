
from importlib import import_module

try:
    BeautifulSoup = import_module("bs4").BeautifulSoup
except ModuleNotFoundError as exc:
    if exc.name != "bs4":
        raise
    raise SystemExit(
        "Missing dependency 'beautifulsoup4'. Install it with: "
        "python -m pip install beautifulsoup4 lxml"
    ) from exc
import pandas as pd
import os

# 1. Read saved HTML
file_path = r"D:\mumbai job scraper\html\internshala.html"

with open(file_path, "r", encoding="utf-8") as file:
    html = file.read()

# 2. Parse HTML
soup = BeautifulSoup(html, "lxml")

# 3. Find job cards
# Generic initial selectors; adjust after inspecting your HTML.
job_cards = soup.select(
    ".individual_internship, .job-card, .job")

print("Job cards found:", len(job_cards))

jobs = []

# 4. Extract information
for card in job_cards:

    title = card.select_one(
        ".job-internship-name, .profile, h3, h2"
    )

    company = card.select_one(
        ".company_name, .company, .company-name"
    )

    location = card.select_one(
        ".locations, .location"
    )

    salary = card.select_one(
        ".stipend, .salary"
    )

    link = card.select_one("a[href]")

    jobs.append({
        "Job Title": title.get_text(" ", strip=True) if title else "",
        "Company": company.get_text(" ", strip=True) if company else "",
        "Location": location.get_text(" ", strip=True) if location else "",
        "Salary": salary.get_text(" ", strip=True) if salary else "",
        "Job URL": link.get("href", "") if link else ""
    })

# 5. Convert into DataFrame
df = pd.DataFrame(jobs)

# 6. Remove duplicate rows
if not df.empty:
    df.drop_duplicates(inplace=True)

# 7. Create data folder
os.makedirs("data", exist_ok=True)

# 8. Export CSV
df.to_csv(
    "data/internshala_jobs.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCSV created successfully!")
print("Total records:", len(df))
print(df.head(10))
