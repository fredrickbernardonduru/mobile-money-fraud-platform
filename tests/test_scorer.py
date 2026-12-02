from serving.scoring.scorer import FraudScorer


def test_scorer_approves_normal_transaction():
    scorer = FraudScorer(threshold=0.75)
    result = scorer.score({
        "transaction_id": "tx-001",
        "sender_id": "USR_12345",
        "receiver_id": "USR_67890",
        "tx_type": "P2P",
        "amount": 500.0,
        "currency": "KES",
    })
    assert result["decision"] == "APPROVE"
    assert 0.0 <= result["fraud_score"] <= 1.0
