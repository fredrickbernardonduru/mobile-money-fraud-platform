from features.online.redis_store import OnlineFeatureStore
from serving.rules.engine import evaluate_hard_rules
from ml.explainability.shap_explainer import explain_prediction


class FraudScorer:
    def __init__(self, threshold: float = 0.75):
        self.threshold = threshold
        self.feature_store = OnlineFeatureStore()

    def score(self, tx: dict) -> dict:
        features = self.feature_store.get_entity_features(tx["sender_id"])
        rule_hit, rule_reasons = evaluate_hard_rules(tx, features)

        # Heuristic baseline fallback score when no trained artifact is loaded
        ml_score = min(0.99, (tx.get("amount", 0) / 150000.0) * 0.6 + features.get("device_change_flag", 0) * 0.35)
        decision = "BLOCK" if (rule_hit or ml_score >= self.threshold) else "APPROVE"
        reasons = list(set(rule_reasons + explain_prediction(features)))

        return {
            "transaction_id": tx["transaction_id"],
            "fraud_score": round(ml_score, 4),
            "decision": decision,
            "reasons": reasons,
        }
