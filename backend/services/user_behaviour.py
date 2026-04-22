import pandas as pd
from core.db import query
import numpy as np


def build_user_time_profile():
    """
    Builds baseline behavior per user
    """

    sql = """
        SELECT
            customer_id,
            EXTRACT(HOUR FROM txn_time) AS hour
        FROM transactions
    """

    df = query(sql)

    profile = (
        df.groupby("customer_id")["hour"]
        .agg(["mean", "std", "min", "max"])
        .reset_index()
    )

    return profile


# ==============================
# TIME ANOMALY SCORING
# ==============================


def time_anomaly_score(hour, user_profile_row):
    """
    Returns score between 0 and 1
    0 = normal behavior
    1 = highly abnormal
    """

    if user_profile_row is None:
        return 0

    mean = user_profile_row["mean"]
    std = user_profile_row["std"]

    # avoid division by zero
    std = std if std and std > 0 else 1

    z_score = abs((hour - mean) / std)

    # normalize to 0–1 range
    score = min(z_score / 3, 1)

    return float(score)
