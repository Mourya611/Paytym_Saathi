# Paytm Saathi — Architecture & Pilot Blueprint

## 1. Multi-Agent Workflow (LangGraph)

```text
Customer Query
      │
      ▼
[ Intent Classifier ] ──(missing txn ref?)──▶ [ Clarification Prompt ]
      │
      ▼
[ Transaction Investigator ] ──▶ [ Fraud & Risk Engine ] ──▶ [ Policy RAG ]
                                                                   │
                                                                   ▼
[ Grievance Executor ] ◀──(Human Approved)── [ HITL Approval Gate ] ◀── [ Resolution Planner ]
```

### Module Responsibilities

| Layer | Module | Responsibility |
| --- | --- | --- |
| API | `backend/app/api/routes.py` | REST endpoints for chat, transaction lookup, HITL approvals, and case status |
| Agents | `backend/app/agents/graph.py` | LangGraph `StateGraph` wiring and conditional routing |
| State | `backend/app/agents/state.py` | Typed workflow state shared across nodes |
| Transaction Intel | `backend/app/services/transaction_service.py` | Read-only transaction record & status lookup |
| Risk Intel | `backend/app/services/risk_engine.py` | Rule-based anomaly detection and risk scoring |
| Policy RAG | `backend/app/services/policy_rag.py` | Retrieval over verified grievance and RBI/NPCI policies |
| Grievance Ops | `backend/app/services/grievance_service.py` | Idempotent case creation, categorization, and status tracking |

## 2. Human-in-the-Loop & Safety Controls

- **No Autonomous Sensitive Actions:** Complaint registration, risk escalations, and account holds require explicit approval state transition.
- **No Hallucinated Outcomes:** Responses must cite retrieved transaction records and policy chunks; refunds are never guaranteed by the agent.
- **Idempotency & Audit Trail:** Every proposed and executed action is recorded in `audit_logs` with duplicate-action prevention.

## 3. 45-Day Pilot Scope & Target Metrics

### Pilot Workflows
1. **Payment Issue Investigation** — Debited-but-not-credited & pending UPI transactions.
2. **Suspicious Transaction Assistance** — Risk indicator analysis & actionable safety guidance.
3. **Grievance Registration & Tracking** — Categorized case generation & transparent status updates.

### Target Metrics
- Correct issue classification: >= 90%
- Evidence-backed responses: >= 95%
- Complaint auto-categorization: >= 70%
- Median case-handling time reduction: >= 25%
- Duplicate action prevention: 100% in tested scenarios
- Unapproved sensitive actions: 0
