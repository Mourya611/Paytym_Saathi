# Paytm Saathi — AI-Powered Financial Trust & Resolution Agent

> **From Financial Confusion to Evidence-Backed Resolution.**

**Hackathon Theme:** Cross-Cutting Plays  
**Problem Focus:** Trust as a Product Feature — Fraud, Scams and Grievance Handling  
**Team:** TriNex  
- **Mourya Yarla** (`mourya.yarla@gmail.com`)
- **Dheeraj Kakimani** (`kakimanidheeraj@gmail.com`)
- **Shashank Kuraba** (`kurubashashank5@gmail.com`)

---

## Overview

**Paytm Saathi** is an AI-powered financial trust and resolution assistant designed to investigate digital payment issues, surface fraud and scam indicators, retrieve verified grievance policies, and coordinate human-supervised resolution workflows.

This repository is the **starter scaffold** containing the project structure, configuration, database schema placeholders, interface contracts, and module stubs.

## Core Capabilities (Planned)

1. **Intelligent Financial Assistant** — Natural-language intent classification and structured collection of missing transaction references (`TXN` / `UTR`).
2. **Transaction Intelligence** — Retrieval and contextual analysis of transaction statuses, timestamps, amounts, and settlement state.
3. **Fraud & Risk Intelligence** — Rule-based checks and anomaly indicators for suspicious payment requests, scam patterns, and unauthorized activity.
4. **Policy-Grounded RAG System** — Evidence-backed retrieval over verified RBI, NPCI UPI, and grievance-redressal policy documents.
5. **Autonomous Resolution Agent (LangGraph)** — Stateful multi-agent orchestration with conditional routing and auditability.
6. **Human-in-the-Loop (HITL) Approval** — Explicit user/human confirmation before sensitive actions (grievance filing, fraud escalation), with duplicate-action prevention.

## Technology Stack

- **Agent Orchestration:** LangGraph, LangChain
- **Backend API:** Python, FastAPI, Pydantic
- **Database:** PostgreSQL
- **Frontend:** React, TypeScript, Vite
- **Containerization:** Docker & Docker Compose

## Repository Structure

```text
Paytym_Saathi/
├── .env.example                 # Environment variable template
├── .gitignore                   # Git ignore rules
├── README.md                    # Project overview and setup
├── docker-compose.yml           # Local multi-service container orchestration
├── docs/
│   └── architecture.md          # System architecture, safety guardrails, and pilot plan
├── db/
│   └── init.sql                 # Starter PostgreSQL DDL schema
├── data/
│   ├── policies/                # Verified policy KB documents for RAG
│   └── synthetic/               # Synthetic transaction & grievance fixtures
├── backend/
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py              # FastAPI entrypoint
│   │   ├── core/                # App configuration
│   │   ├── db/                  # Database session and ORM models
│   │   ├── schemas/             # Pydantic request/response contracts
│   │   ├── agents/              # LangGraph state and multi-agent graph stubs
│   │   ├── services/            # Transaction, Risk, RAG, and Grievance service stubs
│   │   └── api/                 # Versioned REST endpoints
│   └── tests/                   # Starter test suite
└── frontend/
    ├── index.html
    ├── package.json
    ├── tsconfig.json
    ├── vite.config.ts
    └── src/                     # Minimal React + Vite starter shell
```

## Getting Started (Starter Setup)

### 1. Configure Environment
```bash
cp .env.example .env
```

### 2. Backend (Local Python)
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 3. Frontend (Local Vite)
```bash
cd frontend
npm install
npm run dev
```

### 4. Docker Compose
```bash
docker compose up --build
```

## Safety & Regulatory Guardrails

- Paytm Saathi acts strictly as an **AI assistance and workflow-orchestration layer**, not as an independent financial or banking institution.
- The prototype uses **synthetic transaction data**, simulated payment statuses, and a controlled policy knowledge base.
- The system **never** independently promises refunds, invents transaction outcomes, or executes sensitive actions without explicit human approval.
- Designed with alignment to RBI customer-protection guidelines, RBI Integrated Ombudsman Scheme workflows, NPCI UPI dispute procedures, and DPDP privacy principles.
