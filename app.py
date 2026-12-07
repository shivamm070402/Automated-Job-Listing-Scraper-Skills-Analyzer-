
import importlib

try:
    st = importlib.import_module("streamlit")
except ModuleNotFoundError as exc:
    if exc.name != "streamlit":
        raise
    raise RuntimeError(
        "Streamlit is required to run this dashboard. Install it with: pip install streamlit"
    ) from exc
import pandas as pd
import os

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Internshala Job Analytics",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Internshala Job Analytics Dashboard")
st.caption("Multi-category job listings analysis")

# --------------------------------
# LOAD CSV
# --------------------------------

FILE_PATH = "data/internshala_jobs.csv"

if not os.path.exists(FILE_PATH):
    st.error("CSV file not found! Check data/internshala_jobs.csv")
    st.stop()

df = pd.read_csv(FILE_PATH)

# Clean column names
df.columns = df.columns.str.strip()

# Ensure expected columns exist
required_columns = [
    "Job Title",
    "Company",
    "Location",
    "Salary",
    "Job URL"
]

for column in required_columns:
    if column not in df.columns:
        df[column] = ""

df = df.fillna("")

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.header("🔎 Job Filters")

search = st.sidebar.text_input(
    "Search Job Title"
)

locations = sorted(
    df["Location"].unique().tolist()
)

selected_location = st.sidebar.multiselect(
    "Select Location",
    locations
)

companies = sorted(
    df["Company"].unique().tolist()
)

selected_company = st.sidebar.multiselect(
    "Select Company",
    companies
)

# --------------------------------
# FILTER DATA
# --------------------------------

filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["Job Title"].str.contains(
            search, case=False, na=False
        )
    ]

if selected_location:
    filtered_df = filtered_df[
        filtered_df["Location"].isin(selected_location)
    ]

if selected_company:
    filtered_df = filtered_df[
        filtered_df["Company"].isin(selected_company)
    ]

# --------------------------------
# KPI CARDS
# --------------------------------

st.subheader("📊 Job Market Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Jobs",
    len(filtered_df)
)

col2.metric(
    "Total Companies",
    filtered_df["Company"].nunique()
)

col3.metric(
    "Total Locations",
    filtered_df["Location"].nunique()
)

st.divider()

# --------------------------------
# CHARTS
# --------------------------------

st.subheader("📈 Job Analytics")

chart1, chart2 = st.columns(2)

with chart1:

    location_data = (
        filtered_df["Location"]
        .replace("", "Not specified")
        .value_counts()
        .head(10)
        .reset_index()
    )

    location_data.columns = ["Location", "Jobs"]

    st.bar_chart(location_data, x="Location", y="Jobs")

with chart2:

    company_data = (
        filtered_df["Company"]
        .replace("", "Not specified")
        .value_counts()
        .head(10)
        .reset_index()
    )

    company_data.columns = ["Company", "Jobs"]

    st.bar_chart(company_data, x="Company", y="Jobs")

# --------------------------------
# JOB LISTINGS
# --------------------------------

st.divider()

st.subheader("📋 Job Listings")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# DOWNLOAD CSV
# --------------------------------

st.download_button(
    label="⬇ Download Filtered Jobs CSV",
    data=filtered_df.to_csv(index=False).encode("utf-8-sig"),
    file_name="filtered_internshala_jobs.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")
