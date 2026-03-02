import pandas as pd
from database.db import engine

SIZE_MAP = {
    "startup": "small", "small biz": "small", "smb": "small", "small": "small",
    "mid-market": "medium", "medium": "medium", "mid": "medium",
    "enterprise": "large", "big corp": "large", "large": "large",
}

def _normalize_size(df):
    df["company_size"] = df["company_size"].str.lower().map(SIZE_MAP).fillna("unknown")
    return df

def clean_leads():
    conn = engine.raw_connection()
    df = pd.read_sql("SELECT * FROM leads", conn)
    conn.close()

    df = _normalize_size(df)
    df["date"] = pd.to_datetime(df["date"])
    return df

def clean_deals():
    conn = engine.raw_connection()
    df = pd.read_sql("SELECT * FROM deals", conn)
    conn.close()

    df = _normalize_size(df)
    df["close_date"] = pd.to_datetime(df["close_date"])
    return df

def clean_usage():
    conn = engine.raw_connection()
    df = pd.read_sql("SELECT * FROM usage", conn)
    conn.close()

    df = _normalize_size(df)
    df["date"] = pd.to_datetime(df["date"])
    return df