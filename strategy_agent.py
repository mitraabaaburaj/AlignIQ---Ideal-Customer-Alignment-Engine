import os
import requests
from dotenv import load_dotenv
from engine.drift_predictor import predict_drift
from engine.root_cause import explain_root_cause
from config.icp_config import ALIGNMENT_THRESHOLD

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


def run_strategy_agent(mkt, sales, product):

    overall_score = round((mkt["score"] + sales["score"] + product["score"]) / 3, 2)
    drift = predict_drift(sales["trend"])
    cause = explain_root_cause(mkt, sales, product)

    status = "aligned" if overall_score >= ALIGNMENT_THRESHOLD else "drifting"

    prompt = f"""
Overall Alignment Score: {overall_score}% — Status: {status}

Marketing Insight:
Score {mkt['score']}% — {mkt['insight']}

Sales Insight:
Score {sales['score']}% — {sales['insight']}

Product Insight:
Score {product['score']}% — {product['insight']}

Drift Prediction:
{drift['message']}

Root Cause:
{cause['explanation']}

Provide 3 sharp strategic recommendations as a numbered list.
"""

    recommendations = call_gemini(prompt)

    return {
        "overall_score": overall_score,
        "status": status,
        "department_scores": {
            "marketing": mkt["score"],
            "sales": sales["score"],
            "product": product["score"]
        },
        "drift_prediction": drift,
        "root_cause": cause,
        "recommendations": recommendations,
        "insights": {
            "marketing": mkt["insight"],
            "sales": sales["insight"],
            "product": product["insight"]
        }
    }