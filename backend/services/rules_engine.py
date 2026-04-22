import math


def normalize_ratio(value, max_value=1):
    if value is None:
        return 0
    return min(value / max_value, 1)


# -----------------------------------
# Amount anomaly
# -----------------------------------
def amount_risk(current_amount, avg_amount):
    if avg_amount is None or avg_amount == 0:
        return 0

    ratio = current_amount / avg_amount

    if ratio >= 5:
        return 1.0
    elif ratio >= 3:
        return 0.7
    elif ratio >= 2:
        return 0.4
    return 0.0


def time_risk_score(txn_hour, features=None):
    if txn_hour >= 0 and txn_hour <= 5:
        return 1.0
    elif txn_hour >= 22:
        return 0.6
    return 0.0


# def calculate_fraud_score(features, txn):
#     """
#     features = historical user features
#     txn = current transaction payload
#     """

#     score = 0.0

#     # -----------------------------------
#     # 1. Higher than normal transaction
#     # weight = 25%
#     # -----------------------------------
#     score += amount_risk(txn["amount"], features.get("avg_amount")) * 0.25

#     # -----------------------------------
#     # 2. Failed login behavior
#     # weight = 15%
#     # -----------------------------------
#     score += normalize_ratio(features.get("failed_login_rate", 0)) * 0.15

#     # -----------------------------------
#     # 3. Geo switch behavior
#     # weight = 15%
#     # -----------------------------------
#     score += normalize_ratio(features.get("geo_switch_ratio_consecutive", 0)) * 0.15

#     # -----------------------------------
#     # 4. New / untrusted device
#     # weight = 15%
#     # -----------------------------------
#     score += normalize_ratio(features.get("untrusted_ratio", 0)) * 0.15

#     # -----------------------------------
#     # 5. Odd hour transaction
#     # weight = 10%
#     # ----------------------------------
#     score += time_risk_score(txn["hour"]) * 0.10

#     # -----------------------------------
#     # 6. Velocity anomaly
#     # weight = 20%
#     # -----------------------------------
#     max_velocity = features.get("max_velocity_kmh", 0)

#     if max_velocity > 900:
#         velocity_risk = 1.0
#     elif max_velocity > 300:
#         velocity_risk = 0.6
#     else:
#         velocity_risk = 0.0

#     score += velocity_risk * 0.20

#     # Final clamp
#     score = min(round(score, 2), 1.0)

#     return score


def calculate_fraud_score(features, txn):

    breakdown = {}

    breakdown["amount_anomaly"] = (
        amount_risk(txn["amount"], features.get("avg_amount")) * 0.25
    )

    breakdown["login_failure"] = (
        normalize_ratio(features.get("failed_login_rate", 0)) * 0.15
    )

    breakdown["geo_switching"] = (
        normalize_ratio(features.get("geo_switch_ratio_consecutive", 0)) * 0.15
    )

    breakdown["device_risk"] = (
        normalize_ratio(features.get("untrusted_ratio", 0)) * 0.15
    )

    breakdown["odd_hour"] = time_risk_score(txn["hour"]) * 0.10

    max_velocity = features.get("max_velocity_kmh", 0)

    if max_velocity > 900:
        velocity_risk = 1
    elif max_velocity > 300:
        velocity_risk = 0.6
    else:
        velocity_risk = 0

    breakdown["velocity"] = velocity_risk * 0.20

    score = round(sum(breakdown.values()), 2)

    return min(score, 1.0), breakdown


def risk_band(score):
    if score >= 0.80:
        return "HIGH", "BLOCK"
    elif score >= 0.40:
        return "MEDIUM", "REVIEW"
    return "LOW", "APPROVE"
