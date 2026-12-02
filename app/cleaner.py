import csv
import io
import re
from typing import Tuple, Dict, List

def validate_email(email: str) -> bool:
    if not email:
        return False
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, str(email).strip()))

def clean_dataset(csv_text: str) -> Tuple[List[Dict], Dict]:
    reader = csv.DictReader(io.StringIO(csv_text))
    raw_rows = list(reader)
    initial_rows = len(raw_rows)
    
    seen = set()
    cleaned_rows = []
    duplicates_removed = 0
    invalid_emails = 0
    missing_fields = 0

    for row in raw_rows:
        clean_row = {}
        for k, v in row.items():
            if k is None:
                continue
            key = k.strip().lower().replace(" ", "_")
            val = v.strip() if v else ""
            if not val:
                val = "UNKNOWN"
                missing_fields += 1
            clean_row[key] = val

        row_signature = tuple(sorted(clean_row.items()))
        if row_signature in seen:
            duplicates_removed += 1
            continue
        seen.add(row_signature)

        if "email" in clean_row:
            is_valid = validate_email(clean_row["email"])
            clean_row["is_valid_email"] = is_valid
            if not is_valid:
                invalid_emails += 1

        cleaned_rows.append(clean_row)

    stats = {
        "initial_rows": initial_rows,
        "final_rows": len(cleaned_rows),
        "duplicates_removed": duplicates_removed,
        "invalid_emails_flagged": invalid_emails,
        "missing_fields_imputed": missing_fields
    }
    return cleaned_rows, stats