from fastapi import FastAPI
from pydantic import BaseModel
from serving.scoring.scorer import FraudScorer

app = FastAPI(title="Mobile Money Real-Time Fraud Scoring API", version="1.0.0")
scorer = FraudScorer()


class TransactionRequest(BaseModel):
    transaction_id: str
    sender_id: str
    receiver_id: str
    tx_type: str
    amount: float
    currency: str = "KES"
    device_id: str | None = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/score")
def score_transaction(tx: TransactionRequest):
    return scorer.score(tx.model_dump())
