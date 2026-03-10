from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "sample_documents.csv"

def load_documents() -> pd.DataFrame:
    return pd.read_csv(DATA)

def summarize_record(row: pd.Series) -> dict:
    text = str(row.get("text", ""))
    return {
        "doc_id": row["doc_id"],
        "title": row["title"],
        "summary": text[:120],
        "possible_issue": "litigation_hold" if "hold" in text.lower() else "general_review",
    }

if __name__ == "__main__":
    df = load_documents()
    results = [summarize_record(r) for _, r in df.iterrows()]
    print(pd.DataFrame(results))
