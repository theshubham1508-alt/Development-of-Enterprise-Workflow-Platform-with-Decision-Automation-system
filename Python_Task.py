from dataclasses import dataclass
from typing import List, Dict
import json


@dataclass
class WorkflowTask:
    task_id: int
    title: str
    priority: str  # High, Medium, Low
    estimated_hours: float
    status: str = "Pending"


class DecisionAutomationEngine:
    def __init__(self, tasks: List[WorkflowTask]):
        self.tasks = tasks

    def prioritize_tasks(self) -> List[WorkflowTask]:
        order = {"High": 1, "Medium": 2, "Low": 3}
        return sorted(self.tasks, key=lambda t: (order.get(t.priority, 4), t.estimated_hours))

    def recommend_action(self, task: WorkflowTask) -> str:
        if task.priority == "High" and task.estimated_hours <= 4:
            return "Auto-Approve & Execute Immediately"
        elif task.priority == "High":
            return "Escalate to Analysis Agent for Breakdown"
        elif task.priority == "Medium":
            return "Queue for Standard Agent Execution"
        return "Schedule in Background Batch"

    def summary_report(self) -> Dict:
        total_hours = sum(t.estimated_hours for t in self.tasks)
        high_count = sum(1 for t in self.tasks if t.priority == "High")
        return {
            "total_tasks": len(self.tasks),
            "high_priority_tasks": high_count,
            "total_estimated_hours": total_hours,
        }


if __name__ == "__main__":
    sample_tasks = [
        WorkflowTask(1, "Validate Invoice Data", "High", 2.0),
        WorkflowTask(2, "Generate Monthly KPI Report", "Medium", 5.0),
        WorkflowTask(3, "Archive Old Workflow Logs", "Low", 1.5),
        WorkflowTask(4, "Fraud Risk Analysis", "High", 6.0),
    ]

    engine = DecisionAutomationEngine(sample_tasks)
    print("Summary:", json.dumps(engine.summary_report(), indent=2))
    print("\nPrioritized Workflow Decisions:")
    for task in engine.prioritize_tasks():
        print(f"- [{task.priority}] {task.title} -> {engine.recommend_action(task)}")
