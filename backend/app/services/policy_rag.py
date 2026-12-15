"""Policy-grounded RAG retriever stub."""


class PolicyRAGService:
    """Retrieves verified RBI, NPCI UPI, and grievance policies."""

    def retrieve(self, query: str, top_k: int = 3) -> list[dict]:
        """Return relevant policy chunks with source metadata (to be implemented)."""
        raise NotImplementedError("Policy RAG retrieval is not implemented yet.")
