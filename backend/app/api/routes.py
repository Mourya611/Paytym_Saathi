"""Versioned API route placeholders for Paytm Saathi."""

from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import (
    ApprovalDecisionRequest,
    AssistantQueryRequest,
    AssistantQueryResponse,
)

router = APIRouter(prefix="/api/v1", tags=["paytm-saathi"])


@router.post("/assistant/query", response_model=AssistantQueryResponse)
def query_assistant(payload: AssistantQueryRequest) -> AssistantQueryResponse:
    """Submit a customer query to the resolution workflow (stub)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Assistant workflow is not implemented yet.",
    )


@router.get("/transactions/{transaction_ref}")
def get_transaction(transaction_ref: str) -> dict:
    """Inspect a transaction record (stub)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"Transaction lookup for '{transaction_ref}' is not implemented yet.",
    )


@router.post("/approvals/{approval_ref}/decision")
def decide_approval(approval_ref: str, payload: ApprovalDecisionRequest) -> dict:
    """Submit a human-in-the-loop approval decision (stub)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"HITL approval handler for '{approval_ref}' is not implemented yet.",
    )


@router.get("/grievances/{case_ref}")
def get_grievance_case(case_ref: str) -> dict:
    """Retrieve grievance case status (stub)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"Grievance tracking for '{case_ref}' is not implemented yet.",
    )
