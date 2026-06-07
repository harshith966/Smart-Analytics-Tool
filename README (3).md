# Smart Analytics Tool

A no-code analytics dashboard built with **Streamlit** and **Plotly**. Upload any CSV file and instantly explore it — no coding required.

---

## Features

- **CSV Upload** — drag and drop any CSV to load it instantly
- **Dataset Preview** — first 5 rows at a glance
- **Dataset Information** — column names and data types
- **Missing Value Analysis** — per-column null counts + total metric
- **Statistical Summary** — count, mean, std, min, max for all numeric columns
- **Histogram** — distribution of any numeric column
- **Scatter Plot** — relationship between any two numeric columns
- **Bar Chart** — value counts for any categorical column

---

## Project Structure

```
smart_analytics_tool/
├── app.py                  # Main Streamlit source code
├── README.md               # Project documentation (this file)
├── dataset_info.md         # Sample dataset details and links
├── instructions.md         # How to run the project
└── screenshots/
    ├── screenshot_upload_preview.png
    ├── screenshot_missing_stats.png
    └── screenshot_charts.png
```

---

## Requirements

- Python 3.7+
- `streamlit`
- `pandas`
- `plotly`

```bash
pip install streamlit pandas plotly
```

---

## Quick Start

```bash
streamlit run app.py
```

Opens at `http://localhost:8501` — upload any CSV and start exploring.

---

## Works With Any CSV

The tool auto-detects numeric and categorical columns, so it works with any dataset — sales data, survey results, financial records, and more.
