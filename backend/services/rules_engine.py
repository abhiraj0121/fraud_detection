import math


# ---------------------------------------
# SAFE NORMALIZATION
# ---------------------------------------
def normalize(value, max_value=1):
    if value is None:
        return 0.0
    return min(value / max_value, 1.0)


# ---------------------------------------
# 1. AMOUNT ANOMALY SCORE
# ---------------------------------------
def amount_score(txn, features):

    avg = features.get("avg_amount", 0)

    if not avg:
        return 0.0, 0.0

    ratio = txn["amount"] / avg

    if ratio >= 5:
        return 1.0, 0.25
    elif ratio >= 3:
        return 0.7, 0.25
    elif ratio >= 2:
        return 0.4, 0.25

    return 0.0, 0.25


# ---------------------------------------
# 2. LOGIN BEHAVIOR SCORE
# ---------------------------------------
def login_score(features):

    failed = features.get("failed_login_rate", 0)

    score = normalize(failed)

    return score, 0.15


# ---------------------------------------
# 3. DEVICE RISK SCORE
# ---------------------------------------
def device_score(txn, features):

    primary_device = features.get("primary_device")

    if primary_device is None:
        return 0.5, 0.20  # unknown user baseline risk

    if txn["device_id"] != primary_device:
        return 1.0, 0.20

    return 0.0, 0.20


# ---------------------------------------
# 4. GEO RISK SCORE
# ---------------------------------------
def geo_score(txn, features):

    primary_location = str(features.get("primary_location", "")).lower()
    current_location = str(txn.get("location", "")).lower()

    if not primary_location:
        return 0.3, 0.15

    if current_location != primary_location:
        return 1.0, 0.15

    return 0.0, 0.15


# ---------------------------------------
# 5. TIME ANOMALY SCORE
# ---------------------------------------
def time_score(txn, features):

    hour = txn.get("hour", 0)
    primary_hour = features.get("primary_hour")

    if primary_hour is None:
        return 0.3, 0.10

    deviation = abs(hour - int(primary_hour))

    if deviation >= 8:
        return 1.0, 0.10
    elif deviation >= 5:
        return 0.6, 0.10
    elif deviation >= 3:
        return 0.3, 0.10

    return 0.0, 0.10


# ---------------------------------------
# 6. VOLUME / ACTIVITY SCORE
# ---------------------------------------
def volume_score(features):

    txn_count = features.get("txn_count", 0)

    if txn_count < 3:
        return 0.7, 0.05  # new/low history user risk

    return 0.0, 0.05


# ---------------------------------------
# MAIN FRAUD SCORING ENGINE
# ---------------------------------------
def calculate_fraud_score(features, txn):

    breakdown = {}

    amt, w = amount_score(txn, features)
    breakdown["amount_anomaly"] = round(amt * w, 4)

    login, w = login_score(features)
    breakdown["login_behavior"] = round(login * w, 4)

    device, w = device_score(txn, features)
    breakdown["device_risk"] = round(device * w, 4)

    geo, w = geo_score(txn, features)
    breakdown["geo_risk"] = round(geo * w, 4)

    time, w = time_score(txn, features)
    breakdown["time_risk"] = round(time * w, 4)

    vol, w = volume_score(features)
    breakdown["volume_risk"] = round(vol * w, 4)

    score = round(sum(breakdown.values()), 2)

    return min(score, 1.0), breakdown


# ---------------------------------------
# RISK CLASSIFIER
# ---------------------------------------
def risk_band(score):

    if score >= 0.80:
        return "HIGH", "BLOCK"

    elif score >= 0.40:
        return "MEDIUM", "REVIEW"

    return "LOW", "APPROVE"
