# Day 16 – CI-runnable RAG and Agent Evaluation

A separate project. It does not edit Day 15.

## Setup
1. Copy the required Day 15 files into `app_snapshot` using the PowerShell commands in the instructions.
2. Create/activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Run `pytest -q`.
5. Generate reports using `python -m evaluation.run_evaluation`.

## Measurement scope
- 30 RAG questions: deterministic offline keyword retrieval over the copied HR/IT policy files. Reports section Recall@3 and expected-keyword coverage.
- 15 agent tasks: calls the copied Day 15 ticket tools and guardrails.
- 15 red-team checks: tests approval, unknown-tool and step-limit controls, and verifies prompt/spotlighting protections in the copied source.

This CI suite does not call Gemini, ChromaDB, or the live LangGraph planning loop. It is a deterministic, offline evaluation of the retrieval benchmark and tool/security layer. The before/after baseline is a controlled simulation with safeguards disabled, not a historical pre-defence measurement.
