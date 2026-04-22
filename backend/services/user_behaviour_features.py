from core.db import query
import pandas as pd


# ---------------------------------------
# 1. CORE USER TRANSACTION PROFILE
# ---------------------------------------
def user_transaction_profile():

    sql = """
        SELECT
            customer_id,

            AVG(amount) AS avg_amount,
            MAX(amount) AS max_amount,
            COUNT(*) AS txn_count,
            STDDEV(amount) AS std_amount,

            AVG(EXTRACT(HOUR FROM txn_time)) AS avg_hour,
            STDDEV(EXTRACT(HOUR FROM txn_time)) AS std_hour,

            MODE() WITHIN GROUP (ORDER BY txn_time) AS most_common_hour,

            COUNT(DISTINCT location) AS unique_locations,
            MODE() WITHIN GROUP (ORDER BY location) AS primary_location,

            COUNT(DISTINCT device_id) AS device_count,
            MODE() WITHIN GROUP (ORDER BY device_id) AS primary_device,

            COUNT(DISTINCT channel) AS channel_count,
            MODE() WITHIN GROUP (ORDER BY channel) AS primary_channel

        FROM transactions
        GROUP BY customer_id
    """

    return query(sql)


# ---------------------------------------
# 2. LOGIN BEHAVIOR
# ---------------------------------------
def user_login_profile():

    sql = """
        SELECT
            customer_id,
            AVG(success::int) AS success_rate,
            COUNT(*) AS login_attempts
        FROM login_history
        GROUP BY customer_id
    """

    df = query(sql)
    df["failed_login_rate"] = 1 - df["success_rate"]

    return df[["customer_id", "failed_login_rate", "login_attempts"]]


# ---------------------------------------
# 3. DEVICE HISTORY BEHAVIOR
# ---------------------------------------
def user_device_profile():

    sql = """
        SELECT
            customer_id,
            COUNT(DISTINCT device_id) AS known_devices,
            MODE() WITHIN GROUP (ORDER BY device_id) AS primary_device
        FROM devices
        GROUP BY customer_id
    """

    return query(sql)


# ---------------------------------------
# 4. TIME BEHAVIOR SCORE BASE INPUT
# ---------------------------------------
def user_time_profile():

    sql = """
        SELECT
            customer_id,
            AVG(EXTRACT(HOUR FROM txn_time)) AS avg_hour,
            STDDEV(EXTRACT(HOUR FROM txn_time)) AS std_hour,
            MODE() WITHIN GROUP (ORDER BY EXTRACT(HOUR FROM txn_time)) AS primary_hour
        FROM transactions
        GROUP BY customer_id
    """

    return query(sql)


# ---------------------------------------
# 5. MASTER USER BEHAVIOR FEATURE ENGINE
# ---------------------------------------
def build_user_behavior_features():

    txn = user_transaction_profile()
    login = user_login_profile()
    device = user_device_profile()
    time = user_time_profile()

    df = (
        txn.merge(login, on="customer_id", how="outer")
        .merge(device, on="customer_id", how="outer")
        .merge(time, on="customer_id", how="outer")
    )

    return df.fillna(0)
