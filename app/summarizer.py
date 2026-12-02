import os
from typing import Dict
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env in the project root
load_dotenv(override=True)

def generate_executive_summary(filename: str, stats: Dict) -> str:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    
    if not api_key or api_key in ("paste_your_google_ai_studio_key_here", "your_new_google_ai_studio_key_here"):
        return (
            f"Automated ingestion complete for {filename}: processed {stats['initial_rows']} rows, "
            f"removed {stats['duplicates_removed']} duplicates, flagged {stats['invalid_emails_flagged']} invalid emails, "
            f"and saved {stats['final_rows']} clean records. (Set a valid GEMINI_API_KEY in .env for AI commentary.)"
        )

    try:
        client = genai.Client(api_key=api_key)
        prompt = f"""
        You are a Data Operations Analyst. Write a concise, 3-sentence executive summary for a non-technical manager based on this automated data ingestion run:
        - File processed: {filename}
        - Raw rows received: {stats['initial_rows']}
        - Clean rows saved to CRM database: {stats['final_rows']}
        - Duplicate records removed: {stats['duplicates_removed']}
        - Invalid emails flagged: {stats['invalid_emails_flagged']}
        - Missing fields imputed: {stats['missing_fields_imputed']}
        
        Highlight overall data quality health and specify any follow-up action needed on invalid records.
        """
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text.strip()
    except Exception as e:
        return f"Data cleaned and saved ({stats['final_rows']} rows), but AI summary failed: {str(e)}"