import pandas as pd
from services.user_behaviour_features import build_user_behavior_features


def safe_df(df):
    if df is None:
        return pd.DataFrame()
    if isinstance(df, dict):
        return pd.DataFrame([df])
    return df


def build_features():

    df = build_user_behavior_features()

    df = safe_df(df)

    # ensure clean schema
    if "customer_id" not in df.columns:
        return pd.DataFrame()

    return df
