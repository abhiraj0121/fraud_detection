from core.db import query


def device_trust_score():
    sql = """
        SELECT customer_id,
               AVG(trusted::int) AS trust_score,
               (1 - AVG(trusted::int)) AS untrusted_ratio
        FROM devices
        GROUP BY customer_id
    """
    return query(sql)
