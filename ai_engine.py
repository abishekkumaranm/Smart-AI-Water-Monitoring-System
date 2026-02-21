from ml_model import predict_risk

SAFE_LIMITS = {
    "tds": 500,
    "turbidity": 5,
    "temperature": 40,
    "ph_min": 6,
    "ph_max": 8.5
}

DISEASE_MAP = {
    "High TDS": {
        "disease": "Kidney stones, gastrointestinal irritation",
        "prevention": "Use RO purification and boil water"
    },
    "High Turbidity": {
        "disease": "Diarrhea, cholera, typhoid",
        "prevention": "Filter and disinfect water immediately"
    },
    "High Temperature": {
        "disease": "Microbial growth risk",
        "prevention": "Store water in cool environment"
    },
    "pH Imbalance": {
        "disease": "Stomach irritation, pipe corrosion contamination",
        "prevention": "Neutralize water using proper filtration"
    }
}


def detect_trend(values):
    values = list(reversed(values))
    return len(values) >= 10 and all(x < y for x, y in zip(values, values[1:]))


def evaluate(data, last_readings):
    reasons = []
    status = "SAFE"

    if data.tds > SAFE_LIMITS["tds"]:
        reasons.append("High TDS")
    if data.turbidity > SAFE_LIMITS["turbidity"]:
        reasons.append("High Turbidity")
    if data.temperature > SAFE_LIMITS["temperature"]:
        reasons.append("High Temperature")
    if not (SAFE_LIMITS["ph_min"] <= data.ph <= SAFE_LIMITS["ph_max"]):
        reasons.append("pH Imbalance")

    if reasons:
        if len(reasons) >= 3:
            status = "CRITICAL"
        elif len(reasons) == 2:
            status = "UNSAFE"
        else:
            status = "WARNING"

    tds_values = [r.tds for r in last_readings]
    trend_warning = detect_trend(tds_values)

    recommendations = []
    diseases = []

    for reason in reasons:
        info = DISEASE_MAP.get(reason)
        if info:
            diseases.append(info["disease"])
            recommendations.append(info["prevention"])

    recommendation_text = (
        " | ".join(set(recommendations))
        if recommendations
        else "Water quality is normal."
    )

    # 🔥 ML Risk Prediction
    risk_score = predict_risk(data)

    return {
        "status": status,
        "reasons": reasons,
        "diseases": list(set(diseases)),
        "recommendation": recommendation_text,
        "trend_warning": trend_warning,
        "risk_score": risk_score
    }