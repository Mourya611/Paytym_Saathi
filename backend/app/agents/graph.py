"""LangGraph workflow builder stub for Paytm Saathi."""

from app.agents.state import SaathiAgentState


def build_resolution_graph():
    """Construct and compile the Paytm Saathi LangGraph workflow.

    Planned nodes:
    - intent_classifier
    - transaction_investigator
    - risk_engine
    - policy_rag
    - resolution_planner
    - human_approval_gate
    - grievance_executor
    """
    raise NotImplementedError("LangGraph resolution workflow is not implemented yet.")


def run_resolution_workflow(initial_state: SaathiAgentState) -> SaathiAgentState:
    """Execute one step of the resolution workflow (stub)."""
    raise NotImplementedError("Workflow execution is not implemented yet.")
