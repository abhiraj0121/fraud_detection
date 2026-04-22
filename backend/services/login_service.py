from core.db import query


def login_failure_rate():
    sql = """
        SELECT customer_id,
               AVG(success::int) as success_rate
        FROM login_history
        GROUP BY customer_id
    """
    df = query(sql)
    df["failed_login_rate"] = 1 - df["success_rate"]
    return df[["customer_id", "failed_login_rate"]]
