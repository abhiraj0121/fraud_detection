from core.db import query


def build_behavior_profile():

    sql = """
        SELECT
            customer_id,

            -- SINGLE SOURCE FINANCIAL MEMORY
            AVG(amount) AS avg_amount,
            MAX(amount) AS max_amount,
            COUNT(*) AS txn_count,

            -- DEVICE MEMORY
            COUNT(DISTINCT device_id) AS known_devices,
            MODE() WITHIN GROUP (ORDER BY device_id) AS primary_device,

            -- LOCATION MEMORY
            MODE() WITHIN GROUP (ORDER BY location) AS primary_location,
            COUNT(DISTINCT location) AS unique_locations,

            -- TIME MEMORY
            AVG(EXTRACT(HOUR FROM txn_time)) AS avg_hour,
            STDDEV(EXTRACT(HOUR FROM txn_time)) AS std_hour,
            MODE() WITHIN GROUP (ORDER BY EXTRACT(HOUR FROM txn_time)) AS primary_hour,

            -- CHANNEL MEMORY
            MODE() WITHIN GROUP (ORDER BY channel) AS primary_channel

        FROM transactions
        GROUP BY customer_id
    """

    return query(sql)
