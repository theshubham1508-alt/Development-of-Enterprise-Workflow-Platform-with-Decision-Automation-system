# Development of Enterprise Workflow Platform with Decision Automation System

**Intern:** Shubham Kumar (`theshubham1508-alt`)  
**Program:** Infosys Springboard Virtual Internship 7.0 (Batch 5, Project Code `#M-5-7`)  
**Project Title:** AI Agent Coordination & Decision Engine  
**Module:** M5 — Analysis Agent & Decision Agent  

---

## Completed Tracker Items

- **Python Task (`Python_Task.py`):** End-to-end M5 pipeline runner connecting `AnalysisAgent` and `DecisionAgent` using `AgentInput` / `AgentResponse` contracts.
- **SQL Task (`SQL_Task.sql`):** Relational schema and sample records for `agent_executions`, `sales_analysis_logs`, and `decision_option_scores`.
- **Architecture (`Architecture.md`):** Component overview for `schemas.py`, `analysis_agent.py`, and `decision_agent.py`.
- **Model Research (`Model_Research.md`):** Technical notes on M5 schema contracts, analysis thresholds, and score normalization logic.

---

## M5 Source Files

All core M5 deliverables and unit tests are included in the root directory:

| File | Description |
| :--- | :--- |
| `schemas.py` | Provisional Pydantic schemas (`AgentInput`, `AgentResponse`, `AgentError`, `AnalysisInput`, `AnalysisResult`, `DecisionOption`, `DecisionCriteria`, `DecisionInput`, `DecisionResult`, `WorkflowResponse`) with `extra="forbid"`. |
| `analysis_agent.py` | `AnalysisAgent` evaluating sales % change, customer complaints (`> 20`), and customer satisfaction (`< 70%`). |
| `decision_agent.py` | `DecisionAgent` normalizing benefit/cost/risk scores (`0–100`) and ranking options via `M3_Tools.tools.compare_options`. |
| `main.py` | Standalone workflow execution script running `AnalysisAgent` followed by `DecisionAgent`. |
| `test_analysis.py` | Pytest unit tests for `AnalysisAgent` (sales decrease, positive trend, invalid data, common `execute()` input). |
| `test_decision.py` | Pytest unit tests for `DecisionAgent` (ranking, empty/duplicate options, negative cost, normalization, `execute()`). |

---

## Team Repository & Deployment

- **Team M5 Module:** [vishnusaitej22/ai-agent-coordination-engine — M5](https://github.com/vishnusaitej22/ai-agent-coordination-engine/tree/main/M5)
- **Frontend Preview (Cloudflare Pages):** [AgentFlow Dashboard](https://45bfa543.ai-agent-coordination-engine.pages.dev) *(backend API integration pending)*
