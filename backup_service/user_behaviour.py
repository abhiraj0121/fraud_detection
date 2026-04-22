from core.db import query
import numpy as np


# ---------------------------------------
# 1. USER BEHAVIOR MEMORY PROFILE
# ---------------------------------------
def build_user_time_profile():
    sql = """
        SELECT
            customer_id,

            AVG(EXTRACT(HOUR FROM txn_time)) AS avg_hour,
            STDDEV(EXTRACT(HOUR FROM txn_time)) AS std_hour,

            MODE() WITHIN GROUP (ORDER BY EXTRACT(HOUR FROM txn_time)) AS primary_hour,

            COUNT(*) AS total_txns
        FROM transactions
        GROUP BY customer_id
    """

    df = query(sql)
    return df


# ---------------------------------------
# 2. TIME ANOMALY SCORE (IMPROVED)
# ---------------------------------------
def time_anomaly_score(txn_hour, user_profile_row):
    """
    Compares current transaction time vs user behavioral memory
    """

    if user_profile_row is None or user_profile_row.empty:
        return 0.0

    row = user_profile_row.iloc[0]

    avg_hour = row.get("avg_hour")
    std_hour = row.get("std_hour")
    primary_hour = row.get("primary_hour")

    score = 0.0

    # -----------------------------------
    # deviation from avg behavior
    # -----------------------------------
    if avg_hour is not None:
        deviation = abs(txn_hour - avg_hour)

        if deviation >= 8:
            score += 0.7
        elif deviation >= 5:
            score += 0.4
        elif deviation >= 3:
            score += 0.2

    # -----------------------------------
    # deviation from primary behavior
    # -----------------------------------
    if primary_hour is not None:
        if abs(txn_hour - int(primary_hour)) >= 6:
            score += 0.5
        elif abs(txn_hour - int(primary_hour)) >= 3:
            score += 0.2

    # -----------------------------------
    # volatility check (user habit instability)
    # -----------------------------------
    if std_hour is not None and std_hour > 4:
        score += 0.2

    return min(score, 1.0)
