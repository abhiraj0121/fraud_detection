from core.db import query
import numpy as np


def get_geo_distribution():
    sql = """
        SELECT customer_id, location, COUNT(*) as count
        FROM transactions
        GROUP BY customer_id, location
    """
    return query(sql)


def geo_entropy(df):
    def entropy(x):
        p = x / x.sum()
        return -(p * np.log2(p)).sum()

    return (
        df.groupby("customer_id")["count"]
        .apply(entropy)
        .reset_index(name="geo_entropy")
    )


def geo_switch_ratio():
    sql = """
        SELECT customer_id,
               COUNT(*) as total_txns,
               COUNT(DISTINCT location) as unique_locations
        FROM transactions
        GROUP BY customer_id
    """
    df = query(sql)
    df["geo_switch_ratio"] = df["unique_locations"] / df["total_txns"]
    return df


def geo_features():
    df = get_geo_distribution()
    entropy_df = geo_entropy(df)
    switch_df = geo_switch_ratio()

    return entropy_df.merge(switch_df, on="customer_id")
