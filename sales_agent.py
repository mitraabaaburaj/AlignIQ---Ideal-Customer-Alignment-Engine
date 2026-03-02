import os
import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def _calculate_score(df, icp):
    if df.empty:
        return 0.0
    match = df[df["company_size"] == icp["company_size"]]
    return round((len(match) / len(df)) * 100, 2)


def _calculate_trend(df, icp):
    df = df.copy()
    df["week"] = df["close_date"].dt.isocalendar().week

    weekly = (
        df.groupby("week")
        .apply(lambda x: round((x["company_size"] == icp["company_size"]).mean() * 100, 2))
        .tolist()
    )

    return weekly[-8:] if len(weekly) >= 8 else weekly


def _revenue_by_segment(df):
    return df.groupby("company_size")["deal_value"].sum().to_dict()


def call_gemini(prompt: str):
    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()

    return data["candidates"][0]["content"]["parts"][0]["text"]


def run_sales_agent(df, icp):
    score = _calculate_score(df, icp)
    trend = _calculate_trend(df, icp)
    dominant_segment = (
        df["company_size"].value_counts().idxmax()
        if not df.empty else "unknown"
    )
    revenue_dist = _revenue_by_segment(df)

    prompt = f"""
Alignment Score: {score}%
Weekly Trend: {trend}
Dominant Segment: {dominant_segment}
Revenue by Segment: {revenue_dist}
Target ICP: {icp['company_size']} companies

Provide a sharp 2-sentence sales alignment insight.
"""

    insight = call_gemini(prompt)

    return {
        "score": score,
        "trend": trend,
        "dominant_segment": dominant_segment,
        "revenue_distribution": revenue_dist,
        "insight": insight
    }