"""Shared LangGraph workflow state definition (starter)."""

from typing import TypedDict


class SaathiAgentState(TypedDict, total=False):
    """State passed across Paytm Saathi LangGraph nodes."""

    session_id: str
    customer_id: str
    user_message: str
    transaction_ref: str | None
    issue_category: str
    transaction_context: dict
    risk_assessment: dict
    policy_citations: list[str]
    recommended_action: str
    requires_human_approval: bool
    approval_status: str
    response_text: str
