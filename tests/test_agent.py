
from evaluation.agent_evaluator import evaluate_agent


def test_agent_tool_tasks_run():
    result = evaluate_agent()

    assert result["total"] == 15
    assert result["success_rate"] >= 0.80
