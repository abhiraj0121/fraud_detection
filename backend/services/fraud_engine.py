import pandas as pd

from services.feature_engineering import build_features
from services.rules_engine import calculate_fraud_score, risk_band
from services.reason_engine import generate_reasons


def check_transaction(txn):

    customer_id = txn["customer_id"]

    # -----------------------------------
    # 1. LOAD FEATURES (ONE SOURCE ONLY)
    # -----------------------------------
    df = build_features()

    features = {}

    if isinstance(df, pd.DataFrame) and not df.empty:

        match = df[df["customer_id"] == customer_id]

        if len(match) > 0:
            features = match.iloc[0].to_dict()
            print(f"Features loaded for customer_id={customer_id}; features={features}")

    # -----------------------------------
    # 2. RULES ENGINE (ONLY SCORING LAYER)
    # -----------------------------------
    score, breakdown = calculate_fraud_score(features, txn)

    # -----------------------------------
    # 3. DECISION ENGINE
    # -----------------------------------
    risk, decision = risk_band(score)

    # -----------------------------------
    # 4. REASON ENGINE (EXPLANATION ONLY)
    # -----------------------------------
    reasons = generate_reasons(features, txn, breakdown)

    # -----------------------------------
    # 5. RESPONSE
    # -----------------------------------
    return {
        "customer_id": customer_id,
        "fraud_score": score,
        "risk": risk,
        "decision": decision,
        "reasons": reasons,
        "breakdown": breakdown,
    }
