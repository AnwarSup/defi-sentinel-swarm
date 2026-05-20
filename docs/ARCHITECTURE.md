# Architecture: DeFi Sentinel Swarm

## Reasoning loop
1. Normalize scenario inputs.
2. Route context to specialist agents.
3. Collect verdicts with severity, confidence, rationale, evidence.
4. Run verifier for consistency and confidence thresholds.
5. Emit operator-readable next actions.

## Extension points
- Add real data connectors in `backend/connectors/`.
- Replace deterministic mock scoring with LLM calls.
- Persist verdicts to Postgres or SQLite.
- Add dashboard charts in `frontend/`.
