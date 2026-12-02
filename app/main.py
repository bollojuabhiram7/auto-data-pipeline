import sqlite3
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.cleaner import clean_dataset
from app.database import save_batch, init_db, DB_PATH
from app.summarizer import generate_executive_summary

app = FastAPI(title="Automated Data Ingestion & AI Reporting Pipeline")

@app.on_event("startup")
def startup():
    init_db()

@app.post("/ingest/")
async def ingest_file(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported.")
    
    contents = await file.read()
    csv_text = contents.decode("utf-8-sig")
    
    cleaned_rows, stats = clean_dataset(csv_text)
    ai_summary = generate_executive_summary(file.filename, stats)
    batch_id = save_batch(file.filename, stats, cleaned_rows, ai_summary)
    
    return {
        "status": "success",
        "batch_id": batch_id,
        "filename": file.filename,
        "pipeline_metrics": stats,
        "executive_summary": ai_summary,
        "sample_clean_data": cleaned_rows[:3]
    }

@app.get("/history/")
def get_ingestion_history():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM ingestion_logs ORDER BY id DESC LIMIT 10").fetchall()
    return {"recent_runs": [dict(r) for r in rows]}