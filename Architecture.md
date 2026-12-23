# M5 Architecture — Analysis Agent & Decision Agent

## Handoff Contract (Pydantic `extra="forbid"`)

```text
AgentInput(task_id, user_request, context)
   │
   ▼
AnalysisAgent.execute()
   ├── validates AnalysisInput(research_data)
   ├── checks sales % change, complaints (>20), CSAT (<70%)
   └── returns AgentResponse(status="completed", next_agent="decision_agent", result=AnalysisResult)
   │
   ▼
DecisionAgent.execute()
   ├── validates DecisionInput(analysis_result, available_options, evaluation_criteria)
   ├── normalizes DecisionOption(cost, benefit, risk) with min-max scaling
   ├── calls M3_Tools.tools.compare_options(...)
   └── returns AgentResponse(status="completed", next_agent=None, result=DecisionResult)
