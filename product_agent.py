import os
import pandas as pd
import requests
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")


def call_gemini(prompt: str):
    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"

    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    headers = {"Content-Type": "application/json"}
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


def _run_clustering(df):
    df = df.copy()
    le = LabelEncoder()
    df["size_encoded"] = le.fit_transform(df["company_size"].astype(str))

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df["cluster"] = kmeans.fit_predict(df[["size_encoded", "session_count"]])
    return df


def _calculate_score(df, icp):
    if df.empty:
        return 0.0
    return round((df["company_size"] == icp["company_size"]).mean() * 100, 2)


def _calculate_trend(df, icp):
    df = df.copy()
    df["week"] = df["date"].dt.isocalendar().week

    weekly = (
        df.groupby("week")
        .apply(lambda x: round((x["company_size"] == icp["company_size"]).mean() * 100, 2))
        .tolist()
    )

    return weekly[-8:] if len(weekly) >= 8 else weekly


def run_product_agent(df, icp):
    clustered_df = _run_clustering(df)

    dominant_cluster = clustered_df["cluster"].value_counts().idxmax()
    dominant_segment = clustered_df[
        clustered_df["cluster"] == dominant_cluster
    ]["company_size"].value_counts().idxmax()

    score = _calculate_score(df, icp)
    trend = _calculate_trend(df, icp)
    top_features = df["feature_used"].value_counts().head(3).to_dict()

    prompt = f"""
Alignment Score: {score}%
Weekly Trend: {trend}
Dominant User Segment: {dominant_segment}
Top Features: {top_features}
Target ICP: {icp['company_size']} companies

Provide a sharp 2-sentence product usage insight.
"""

    insight = call_gemini(prompt)

    return {
        "score": score,
        "trend": trend,
        "dominant_segment": dominant_segment,
        "top_features": top_features,
        "insight": insight
    }