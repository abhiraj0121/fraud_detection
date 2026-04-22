from core.db import query


def login_failure_rate():
    sql = """
        SELECT customer_id,
               AVG(success::int) AS success_rate,
               (1 - AVG(success::int)) AS failed_login_rate
        FROM login_history
        GROUP BY customer_id
    """
    return query(sql)
