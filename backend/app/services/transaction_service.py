"""Transaction intelligence service stub."""

from app.schemas.contracts import TransactionSummary


class TransactionService:
    """Investigates transaction records, payment statuses, and settlement flags."""

    def get_by_reference(self, transaction_ref: str) -> TransactionSummary | None:
        """Retrieve a transaction by reference or UTR (to be implemented)."""
        raise NotImplementedError("Transaction lookup is not implemented yet.")
