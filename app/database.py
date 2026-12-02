import sqlite3
import json
from datetime import datetime
from typing import List, Dict

DB_PATH = "crm_pipeline.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ingestion_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT,
                ingested_at TEXT,
                initial_rows INTEGER,
                final_rows INTEGER,
                duplicates_removed INTEGER,
                invalid_emails INTEGER,
                ai_summary TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS clean_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                batch_id INTEGER,
                record_json TEXT,
                FOREIGN KEY (batch_id) REFERENCES ingestion_logs(id)
            )
        """)

def save_batch(filename: str, stats: Dict, clean_rows: List[Dict], ai_summary: str) -> int:
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            """
            INSERT INTO ingestion_logs 
            (filename, ingested_at, initial_rows, final_rows, duplicates_removed, invalid_emails, ai_summary)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                filename,
                datetime.utcnow().isoformat(),
                stats["initial_rows"],
                stats["final_rows"],
                stats["duplicates_removed"],
                stats["invalid_emails_flagged"],
                ai_summary,
            ),
        )
        batch_id = cursor.lastrowid
        conn.executemany(
            "INSERT INTO clean_records (batch_id, record_json) VALUES (?, ?)",
            [(batch_id, json.dumps(row)) for row in clean_rows],
        )
    return batch_id