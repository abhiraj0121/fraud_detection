from services.rules_engine import amount_risk
from services.user_behaviour import time_anomaly_score


def generate_reasons(features, txn):
    reasons = []

    # --------------------------
    # 1. Amount anomaly
    # --------------------------
    amt = amount_risk(txn["amount"], features.get("avg_amount"))
    if amt > 0:
        reasons.append(f"Unusual transaction amount detected (risk={amt})")

    # --------------------------
    # 2. Failed login
    # --------------------------
    if features.get("failed_login_rate", 0) > 0.5:
        reasons.append("Multiple failed login attempts detected")

    # --------------------------
    # 3. Geo switching
    # --------------------------
    if features.get("geo_switch_ratio_consecutive", 0) > 0.6:
        reasons.append("Frequent location switching detected")

    # --------------------------
    # 4. Device risk
    # --------------------------
    if features.get("untrusted_ratio", 0) > 0.5:
        reasons.append("Device appears untrusted or new")

    # --------------------------
    # 5. Velocity
    # --------------------------
    if features.get("max_velocity_kmh", 0) > 300:
        reasons.append("Abnormal movement velocity detected")

    # --------------------------
    # 6. Time behavior anomaly
    # --------------------------
    time_risk = time_anomaly_score(txn["hour"], features)

    if time_risk > 0.5:
        reasons.append("Transaction time deviates from user's normal activity pattern")

    # 🔥 CRITICAL FIX
    return reasons or []
