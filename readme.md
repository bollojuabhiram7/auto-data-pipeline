# Automated Data Ingestion & AI Reporting Pipeline

An event-driven REST microservice built with **FastAPI**, **SQLite**, and the **Gemini API** that automates raw CSV data cleaning, schema standardization, database persistence, and executive reporting.

## Architecture
`CSV Upload (POST /ingest/)` $\rightarrow$ `Schema Normalization & Deduplication` $\rightarrow$ `Regex Email Validation` $\rightarrow$ `SQLite Batch Storage` $\rightarrow$ `Gemini Executive Briefing`

## Key Features
* **Automated Data Hygiene:** Standardizes headers, imputes missing values, removes duplicate records, and validates email formats via regex.
* **Audit Logging & Persistence:** Stores cleaned records and batch metadata (`initial_rows`, `final_rows`, `duplicates_removed`, `invalid_emails`) in SQLite (`GET /history/`).
* **AI Stakeholder Summaries:** Uses `gemini-3.5-flash-lite` to translate pipeline metrics into a concise 3-sentence executive summary with graceful fallback handling.

## Quickstart
1. **Clone & install dependencies:**
   ```bash
   pip install -r requirements.txt