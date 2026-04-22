from services.geo_service import geo_features
from services.login_service import login_failure_rate
from services.device_service import device_trust_score
from services.transaction_service import avg_transaction
from services.user_behaviour import build_user_time_profile


def build_features():
    geo = geo_features()
    login = login_failure_rate()
    device = device_trust_score()
    txn = avg_transaction()
    hour_profile = build_user_time_profile()

    features = (
        geo.merge(login, on="customer_id", how="left")
        .merge(device, on="customer_id", how="left")
        .merge(txn, on="customer_id", how="left")
        .merge(hour_profile, on="customer_id", how="left")
    )

    return features
