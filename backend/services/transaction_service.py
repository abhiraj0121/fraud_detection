from core.db import query


def avg_transaction():
    sql = """
        SELECT customer_id,
               AVG(amount) as avg_amount,
               COUNT(*) as txn_count
        FROM transactions
        GROUP BY customer_id
    """
    return query(sql)
