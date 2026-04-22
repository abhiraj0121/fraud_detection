from services.feature_engineering import build_features
from services.rules_engine import calculate_fraud_score, risk_band
from services.reason_engine import generate_reasons
from services.user_behaviour import time_anomaly_score


def check_transaction(txn):
    customer_id = txn["customer_id"]

    # Build historical features
    df = build_features()

    row = df[df["customer_id"] == customer_id]

    if row.empty:
        features = {}
    else:
        features = row.iloc[0].to_dict()
        print("FEATURES DEBUG:", features)

    # Calculate fraud score
    score, breakdown = calculate_fraud_score(features, txn)

    # ----------------------------
    # behavioral time anomaly
    # ----------------------------
    hour = txn["hour"]
    time_risk = time_anomaly_score(hour, features)

    score += time_risk * 0.10
    # clamp score
    score = min(round(score, 2), 1.0)

    # ----------------------------
    # decision
    # ----------------------------
    risk, decision = risk_band(score)

    # explainability layer
    reasons = generate_reasons(features, txn)

    if time_risk > 0.5:
        reasons.append("Transaction time deviates from user’s normal behavior")

    return {
        "customer_id": customer_id,
        "fraud_score": score,
        "risk": risk,
        "decision": decision,
        "reasons": reasons,
        "breakdown": breakdown,
    }
