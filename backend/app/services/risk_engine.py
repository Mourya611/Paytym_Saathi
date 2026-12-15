"""Fraud and risk intelligence engine stub."""


class RiskEngine:
    """Evaluates rule-based fraud indicators and transaction anomaly signals."""

    def evaluate(self, transaction_context: dict, message: str) -> dict:
        """Return risk score, severity, and triggered indicators (to be implemented)."""
        raise NotImplementedError("Risk engine evaluation is not implemented yet.")
