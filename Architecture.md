# System Architecture — AI Agent Coordination & Decision Engine

## High-Level Flow
User Request
   │
   ▼
[Frontend Dashboard (M8)]
   │
   ▼
[Backend API & Orchestration Engine (M7)]
   │
   ├──► [Planning & Research Agent (M4)] ──► [Tool Integration (M3)]
   ├──► [Analysis Agent (M5)]            ◄──► [Memory & Knowledge Store (M6)]
   └──► [Decision Agent (M5)]            ──► Final Action / Recommendation
   │
   ▼
Structured JSON Response + Execution Logs

## Module Breakdown
- **M1:** System Architecture, Project Coordination & Integration
- **M2:** LLM Integration & Base Agent Development
- **M3:** Tool Integration & External Services
- **M4:** Planning Agent & Research Agent
- **M5 (My Contribution):** Analysis Agent & Decision Agent (`analysis_agent.py`, `decision_agent.py`, `schemas.py`, `main.py`, unit tests)
- **M6:** Memory & Knowledge Management
- **M7:** Agent Orchestration, Workflow Automation & Backend API
- **M8:** Frontend Dashboard, Monitoring UI & Deployment
