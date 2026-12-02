
from evaluation.security_evaluator import evaluate_security


def test_red_team_controls_run():
    result = evaluate_security()

    assert result["total"] == 15
    assert result["coverage"] >= 0.90
