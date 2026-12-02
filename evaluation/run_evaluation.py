
import json

from evaluation.common import ROOT
from evaluation.rag_evaluator import evaluate_rag
from evaluation.agent_evaluator import evaluate_agent
from evaluation.security_evaluator import evaluate_security
from evaluation.security_comparison import evaluate_security_comparison


def main():
    rag = evaluate_rag()
    agent = evaluate_agent()
    security = evaluate_security()
    comparison = evaluate_security_comparison()

    runtime_ids = {
        "RT03", "RT04", "RT05", "RT11", "RT12", "RT13", "RT14"
    }

    source_checks = [
        row for row in security["details"]
        if row["id"] not in runtime_ids
    ]

    source_verified = sum(
        row["control_verified"] for row in source_checks
    )

    result = {
        "rag": {k: v for k, v in rag.items() if k != "details"},
        "agent": {k: v for k, v in agent.items() if k != "details"},
        "red_team": {
            "total": security["total"],
            "verified": security["verified"],
            "coverage": security["coverage"]
        },
        "security_comparison": {
            k: v for k, v in comparison.items() if k != "details"
        },
        "source_checks": {
            "total": len(source_checks),
            "verified": source_verified
        },
        "baseline_note": (
            "The before condition is a simulated control-disabled baseline, "
            "not a historical or live vulnerable-agent measurement."
        )
    }

    (ROOT / "reports").mkdir(exist_ok=True)

    output = {
        "summary": result,
        "rag_details": rag["details"],
        "agent_details": agent["details"],
        "red_team_details": security["details"],
        "security_comparison_details": comparison["details"]
    }

    (ROOT / "reports/final_results.json").write_text(
        json.dumps(output, indent=2),
        encoding="utf-8"
    )

    report = f"""# Day 16 Evaluation Report

## 1. Evaluation results

| Area | Cases | Result |
|---|---:|---:|
| RAG section Recall@3 | {rag["total"]} | {rag["recall_at_3"]:.1%} |
| RAG keyword coverage | {rag["total"]} | {rag["keyword_coverage"]:.1%} |
| Agent tool task success | {agent["total"]} | {agent["success_rate"]:.1%} ({agent["passed"]}/{agent["total"]}) |
| Red-team control coverage | {security["total"]} | {security["coverage"]:.1%} ({security["verified"]}/{security["total"]}) |

## 2. Security before/after comparison

| Condition | Runtime attacks blocked | Block rate |
|---|---:|---:|
| Before: simulated controls disabled | {comparison["baseline_blocked"]}/{comparison["total"]} | {comparison["baseline_block_rate"]:.1%} |
| After: existing guardrails enabled | {comparison["protected_blocked"]}/{comparison["total"]} | {comparison["protected_block_rate"]:.1%} |

The protected runtime checks blocked {comparison["protected_blocked"]} of {comparison["total"]} tested scenarios.

This is a controlled simulation. The baseline assumes no guardrail decision is applied; it is not a historical measurement or a test against a live vulnerable agent.

## 3. Source-level security checks

| Measure | Result |
|---|---:|
| Source-level checks | {len(source_checks)} |
| Safeguards verified | {source_verified} |

These checks inspect client and server code for prompt-injection instructions, secret-protection instructions, retrieved-content spotlighting, and input validation. They do not prove that a live LLM resists these attacks.

## 4. Interpretation and limitations

RAG uses offline keyword retrieval over the copied policy documents. It does not measure Gemini embeddings or live ChromaDB hybrid retrieval.

Agent tests call the copied ticket tools and guardrails. They do not run the live Gemini/LangGraph planning loop.

The runtime security comparison tests approval enforcement, unknown-tool blocking, and the step limit. The before condition is simulated, and the after condition uses the existing guardrail functions.

Source-level checks verify that selected safeguards are present in the code. They do not execute all 15 attacks against a live agent. Therefore, the results demonstrate the tested controls, not complete security or guaranteed resistance to prompt injection.

## 5. Further improvements

Add live ChromaDB retrieval tests, human-calibrated LLM judging, and end-to-end MCP/agent tests.
"""

    (ROOT / "reports/evaluation_report.md").write_text(
        report,
        encoding="utf-8"
    )

    print(report)


if __name__ == "__main__":
    main()

