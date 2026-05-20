# Architecture: DeFi Sentinel Swarm

## System goal

DeFi Sentinel Swarm turns fragmented risk signals into one verified incident assessment. It is intentionally structured like an operator-facing risk system instead of a toy chatbot.

## Reasoning pipeline

1. **Scenario intake**  
   Inputs arrive from a simulated event payload or future live connectors.

2. **Context normalization**  
   Raw metrics are converted into one shared reasoning context so every agent evaluates the same event state.

3. **Specialist evaluation**  
   Each agent scores the event independently:
   - OracleGuard
   - LiquidityScout
   - LiquidationMapper
   - GovernanceRisk

4. **Evidence packaging**  
   Every agent returns:
   - severity
   - confidence
   - rationale
   - structured evidence

5. **Closed-loop verification**  
   The verifier layer measures signal agreement, confidence strength, and duplicate overlap before final classification.

6. **Operator output**  
   Final result includes status, weighted risk, consensus agents, and next actions.

## Why this is agentic

This project is not a single-call wrapper around an LLM. The logic is intentionally decomposed into role-based agents with independent evaluation paths and a separate verification stage. That structure makes it suitable for:

- long-chain reasoning tasks
- multi-agent experimentation
- reliability scoring
- future live automation pipelines

## Current implementation

Current version uses deterministic mock scoring so the demo remains reproducible and testable. This is useful for:

- screenshots
- repeatable API responses
- CI validation
- stable review demos

## Planned upgrades

- live on-chain connectors for price, liquidity, and governance feeds
- historical incident replay engine
- persistent incident store
- alert routing to Telegram / Discord / email
- human-in-the-loop override actions
- model-routing layer for cheap triage vs deep reasoning passes

## Product surfaces

- `backend/app.py` — FastAPI service
- `backend/swarm.py` — multi-agent logic core
- `frontend/index.html` — visual showcase / dashboard shell
- `tests/test_swarm.py` — regression coverage
- `.github/workflows/ci.yml` — CI validation
