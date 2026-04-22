from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime

from services.fraud_engine import check_transaction
from core.kafka_producer import send_message

router = APIRouter()


class TransactionIn(BaseModel):
    customer_id: int
    account_id: int
    amount: float
    txn_type: str
    channel: str
    location: str
    device_id: int


@router.post("/api/check-transaction")
def fraud_check(payload: TransactionIn):
    try:
        txn = payload.model_dump()

        txn["hour"] = datetime.now().hour

        result = check_transaction(txn)

        send_message("transactions.scored", result)

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
