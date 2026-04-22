from core.db import query


def avg_transaction():
    sql = """
        SELECT
            customer_id,
            AVG(amount) AS avg_amount,
            COUNT(*) AS txn_count,
            MAX(amount) AS max_amount
        FROM transactions
        GROUP BY customer_id
    """
    return query(sql)
