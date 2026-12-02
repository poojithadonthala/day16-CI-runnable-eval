
from evaluation.rag_evaluator import evaluate_rag


def test_rag_evaluation_runs():
    result = evaluate_rag()

    assert result["total"] == 30
    assert result["recall_at_3"] >= 0.50
    assert result["keyword_coverage"] >= 0.50
