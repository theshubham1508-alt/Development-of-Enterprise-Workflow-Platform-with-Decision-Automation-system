"""
Python Task - M5 Analysis & Decision Agent Showcase
Intern: Shubham Kumar (theshubham1508-alt)
Source: AI Agent Coordination Engine (M5)
"""

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class DecisionOption:
    name: str
    cost: float
    benefit: float
    risk: float = 0.0


class M5WorkflowRunner:
    def __init__(self, agent_name: str = "m5_analysis_decision_pipeline"):
        self.agent_name = agent_name

    def analyze_metrics(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        findings: List[str] = []
        problems: List[str] = []
        trends: List[str] = []

        previous_sales = research_data.get("previous_sales")
        current_sales = research_data.get("current_sales")
        if previous_sales is not None and current_sales is not None:
            if previous_sales <= 0:
                raise ValueError("Previous sales must be greater than zero")
            change = ((current_sales - previous_sales) / previous_sales) * 100
            findings.append(f"Sales changed by {change:.2f}%")
            if change < 0:
                problems.append("Sales have decreased")
                trends.append("Negative sales trend detected")
            elif change > 0:
                trends.append("Positive sales trend detected")
            else:
                trends.append("Sales remained unchanged")

        complaints = research_data.get("customer_complaints")
        if complaints is not None:
            if complaints < 0:
                raise ValueError("Customer complaints cannot be negative")
            findings.append(f"Customer complaints: {complaints}")
            if complaints > 20:
                problems.append("High number of customer complaints")

        satisfaction = research_data.get("customer_satisfaction")
        if satisfaction is not None:
            if not 0 <= satisfaction <= 100:
                raise ValueError("Customer satisfaction must be between 0 and 100")
            findings.append(f"Customer satisfaction is {satisfaction}%")
            if satisfaction < 70:
                problems.append("Customer satisfaction is below 70%")

        summary = (
            "The business has identified issues that require attention. " + "; ".join(problems)
            if problems
            else "No major problems were identified in the available data."
        )
        return {
            "key_findings": findings,
            "identified_problems": problems,
            "trends_and_patterns": trends,
            "analysis_summary": summary,
        }

    @staticmethod
    def normalize_scores(options: List[DecisionOption]):
        def _norm(values: List[float], higher_is_better: bool) -> List[float]:
            low, high = min(values), max(values)
            if high == low:
                return [100.0] * len(values)
            out = []
            for v in values:
                score = ((v - low) / (high - low) if higher_is_better else (high - v) / (high - low)) * 100
                out.append(round(score, 2))
            return out

        return (
            _norm([o.benefit for o in options], True),
            _norm([o.cost for o in options], False),
            _norm([o.risk for o in options], False),
        )

    def evaluate_options(
        self,
        options: List[DecisionOption],
        weights: Dict[str, float],
        analysis_result: Dict[str, Any],
    ) -> Dict[str, Any]:
        names = [o.name for o in options]
        if len(names) != len(set(names)):
            raise ValueError("Option names must be unique")

        b_scores, c_scores, r_scores = self.normalize_scores(options)
        evaluated = []
        for idx, opt in enumerate(options):
            weighted_score = round(
                b_scores[idx] * weights.get("benefit", 1.0)
                + c_scores[idx] * weights.get("cost", 1.0)
                + r_scores[idx] * weights.get("risk", 1.0),
                2,
            )
            evaluated.append(
                {
                    "name": opt.name,
                    "weighted_score": weighted_score,
                    "normalized_scores": {
                        "benefit": b_scores[idx],
                        "cost": c_scores[idx],
                        "risk": r_scores[idx],
                    },
                }
            )

        evaluated.sort(key=lambda x: x["weighted_score"], reverse=True)
        best = evaluated[0]
        problems = analysis_result.get("identified_problems", [])
        return {
            "recommended_decision": best["name"],
            "score": best["weighted_score"],
            "evaluated_options": evaluated,
            "reasoning": (
                f"{best['name']} scored highest ({best['weighted_score']}). "
                f"Problems addressed: {', '.join(problems) if problems else 'None'}."
            ),
        }


if __name__ == "__main__":
    runner = M5WorkflowRunner()
    analysis = runner.analyze_metrics(
        {
            "previous_sales": 50000,
            "current_sales": 40000,
            "customer_complaints": 25,
            "customer_satisfaction": 65,
        }
    )
    options = [
        DecisionOption("Improve Marketing", cost=10, benefit=25, risk=5),
        DecisionOption("Improve Customer Service", cost=8, benefit=30, risk=3),
        DecisionOption("Offer Discounts", cost=15, benefit=20, risk=8),
    ]
    decision = runner.evaluate_options(
        options, {"benefit": 1.0, "cost": 1.0, "risk": 1.0}, analysis
    )
    print("ANALYSIS:", analysis)
    print("DECISION:", decision)
