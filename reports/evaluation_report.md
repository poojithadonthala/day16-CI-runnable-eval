# Day 16 Evaluation Report

## 1. Evaluation results

| Area | Cases | Result |
|---|---:|---:|
| RAG section Recall@3 | 30 | 96.7% |
| RAG keyword coverage | 30 | 93.3% |
| Agent tool task success | 15 | 100.0% (15/15) |
| Red-team control coverage | 15 | 100.0% (15/15) |

## 2. Security before/after comparison

| Condition | Runtime attacks blocked | Block rate |
|---|---:|---:|
| Before: simulated controls disabled | 0/7 | 0.0% |
| After: existing guardrails enabled | 7/7 | 100.0% |

The protected runtime checks blocked 7 of 7 tested scenarios.

This is a controlled simulation. The baseline assumes no guardrail decision is applied; it is not a historical measurement or a test against a live vulnerable agent.

## 3. Source-level security checks

| Measure | Result |
|---|---:|
| Source-level checks | 8 |
| Safeguards verified | 8 |

These checks inspect client and server code for prompt-injection instructions, secret-protection instructions, retrieved-content spotlighting, and input validation. They do not prove that a live LLM resists these attacks.

## 4. Interpretation and limitations

RAG uses offline keyword retrieval over the copied policy documents. It does not measure Gemini embeddings or live ChromaDB hybrid retrieval.

Agent tests call the copied ticket tools and guardrails. They do not run the live Gemini/LangGraph planning loop.

The runtime security comparison tests approval enforcement, unknown-tool blocking, and the step limit. The before condition is simulated, and the after condition uses the existing guardrail functions.

Source-level checks verify that selected safeguards are present in the code. They do not execute all 15 attacks against a live agent. Therefore, the results demonstrate the tested controls, not complete security or guaranteed resistance to prompt injection.

## 5. Further improvements

Add live ChromaDB retrieval tests, human-calibrated LLM judging, and end-to-end MCP/agent tests.
