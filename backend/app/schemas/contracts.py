"""Starter request/response contract models for Paytm Saathi."""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from pydantic import BaseModel, Field


class IssueCategory(str, Enum):
    """Supported customer financial issue categories."""

    DEBITED_NOT_CREDITED = "DEBITED_NOT_CREDITED"
    PENDING_UPI = "PENDING_UPI"
    SUSPICIOUS_REQUEST = "SUSPICIOUS_REQUEST"
    UNAUTHORIZED_TXN = "UNAUTHORIZED_TXN"
    GRIEVANCE_STATUS = "GRIEVANCE_STATUS"
    GENERAL_INQUIRY = "GENERAL_INQUIRY"


class AssistantQueryRequest(BaseModel):
    """Customer message submitted to Paytm Saathi."""

    session_id: str = Field(..., description="Conversation/session identifier")
    customer_id: str = Field(..., description="Customer identifier")
    message: str = Field(..., min_length=1, description="Natural-language customer query")
    transaction_ref: str | None = Field(
        default=None, description="Optional transaction or UTR reference"
    )


class AssistantQueryResponse(BaseModel):
    """Structured response returned by the resolution workflow."""

    session_id: str
    category: IssueCategory
    summary: str
    requires_human_approval: bool = False
    approval_ref: str | None = None
    citations: list[str] = Field(default_factory=list)


class ApprovalDecisionRequest(BaseModel):
    """Human-in-the-loop approval or rejection payload."""

    approved: bool
    actor: str = Field(..., description="Customer or support operator identifier")
    notes: str | None = None


class TransactionSummary(BaseModel):
    """Read-only transaction metadata contract."""

    transaction_ref: str
    utr_number: str | None = None
    amount: Decimal
    currency: str = "INR"
    payment_status: str
    created_at: datetime
