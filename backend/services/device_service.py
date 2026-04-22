from core.db import query


def device_trust_score():
    sql = """
        SELECT customer_id,
               AVG(trusted) as trust_score
        FROM devices
        GROUP BY customer_id
    """
    df = query(sql)
    df["untrusted_ratio"] = 1 - df["trust_score"]
    return df[["customer_id", "untrusted_ratio"]]
