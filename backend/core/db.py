from sqlalchemy import create_engine

DB_URL = "postgresql+psycopg2://fraud_user:fraud_pass@db:5432/fraud_db"


engine = create_engine(DB_URL)
print("DB ENGINE LOADED:", engine.url)


def query(sql):
    import pandas as pd

    return pd.read_sql(sql, engine)
