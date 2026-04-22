# ---------------------------------------
# MAIN EXPLANATION ENGINE
# ---------------------------------------
def generate_reasons(features, txn, breakdown=None):

    reasons = []

    breakdown = breakdown or {}

    # ---------------------------------------
    # 1. AMOUNT ANOMALY
    # ---------------------------------------
    if breakdown.get("amount_anomaly", 0) > 0:

        avg = features.get("avg_amount", 0)
        ratio = txn["amount"] / avg if avg else 0

        reasons.append(
            f"Transaction amount is {round(ratio, 2)} times higher than user average"
        )

    # ---------------------------------------
    # 2. LOGIN BEHAVIOR
    # ---------------------------------------
    if breakdown.get("login_behavior", 0) > 0:
        reasons.append(
            "User shows unusual login failure pattern compared to normal behavior"
        )

    # ---------------------------------------
    # 3. DEVICE ANOMALY
    # ---------------------------------------
    if breakdown.get("device_risk", 0) > 0:

        reasons.append(
            f"Transaction is using a new or unrecognized device (device_id={txn.get('device_id')})"
        )

    # ---------------------------------------
    # 4. LOCATION ANOMALY
    # ---------------------------------------
    if breakdown.get("geo_risk", 0) > 0:

        primary = features.get("primary_location", "unknown")
        current = txn.get("location", "unknown")

        reasons.append(
            f"Location mismatch detected: usual={primary}, current={current}"
        )

    # ---------------------------------------
    # 5. TIME ANOMALY
    # ---------------------------------------
    if breakdown.get("time_risk", 0) > 0:

        primary_hour = features.get("primary_hour")
        current_hour = txn.get("hour")

        reasons.append(
            f"Transaction time anomaly detected (usual hour ~{primary_hour}, current {current_hour})"
        )

    # ---------------------------------------
    # 6. LOW ACTIVITY / BEHAVIOR SHIFT
    # ---------------------------------------
    if breakdown.get("volume_risk", 0) > 0:

        reasons.append(
            "User has low historical activity, making this transaction statistically risky"
        )

    # ---------------------------------------
    # FINAL FALLBACK
    # ---------------------------------------
    if not reasons:
        reasons.append("No strong anomaly detected in user behavioral profile")

    return reasons
