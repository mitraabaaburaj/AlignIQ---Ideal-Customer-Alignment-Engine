import numpy as np
from config.icp_config import DRIFT_CRITICAL_SCORE

def predict_drift(trend):
    if not trend or len(trend) < 2:
        return {"status": "insufficient_data", "days_until_drift": None, "slope": None}

    x = np.arange(len(trend))
    y = np.array(trend, dtype=float)
    coeffs = np.polyfit(x, y, 1)
    slope = round(float(coeffs[0]), 2)
    current_score = trend[-1]

    if slope >= 0:
        return {"status": "stable", "days_until_drift": None, "slope": slope, "message": "Alignment is stable or improving."}

    weeks_until_critical = (DRIFT_CRITICAL_SCORE - current_score) / slope
    days_until_drift = max(0, round(weeks_until_critical * 7))
    status = "critical" if current_score < DRIFT_CRITICAL_SCORE else "drifting"

    return {"status": status, "days_until_drift": days_until_drift, "slope": slope, "message": f"At current rate, critical drift expected in {days_until_drift} days."}