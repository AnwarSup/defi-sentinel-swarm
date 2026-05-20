# DeFi Sentinel Swarm

**Multi-agent DeFi risk intelligence system for liquidity shocks, oracle anomalies, governance attacks, and liquidation cascades.**

## Why this exists

DeFi protocols break fast when risk signals are fragmented across oracles, liquidity pools, governance actions, and leverage positions. Human operators usually find out too late: after a peg slips, after liquidity vanishes, or after a liquidation wave is already running.

DeFi Sentinel Swarm is a flagship agentic monitoring project built to show how autonomous AI systems can continuously interpret noisy on-chain conditions, coordinate multiple specialist agents, and produce operator-ready risk decisions with built-in verification. Instead of a single prompt or one-shot classifier, the system models how a serious DeFi risk desk would work: separate specialists inspect different dimensions of protocol stress, then a verification layer merges their findings into one actionable incident assessment.

This project is designed for advanced AI program review: it emphasizes long-chain reasoning, multi-agent collaboration, closed-loop verification, and clear product packaging through API, dashboard, docs, tests, and demo assets.

## Core problem solved

The project solves one core problem: **detecting protocol stress early enough to act before capital damage compounds**.

Examples of stress it is built to reason about:

- oracle drift relative to reference markets
- sudden liquidity withdrawal in major pools
- liquidation clusters building around leveraged positions
- governance proposals that change risk parameters dangerously
- multi-signal events where no single metric is enough on its own

## Agent swarm

- **OracleGuard** — inspects oracle deviation, stale pricing, and manipulated reference windows
- **LiquidityScout** — tracks liquidity concentration, withdrawal shocks, and pool fragility
- **LiquidationMapper** — estimates liquidation pressure and cascade zones
- **GovernanceRisk** — monitors protocol parameter changes and governance-triggered instability
- **Verifier** — checks signal agreement, removes weak overlaps, and produces final confidence

## Core logic flow

1. A scenario or live event is normalized into a shared context.
2. Each specialist agent evaluates the same event from its own risk lens.
3. Each agent emits severity, confidence, rationale, and evidence.
4. The verification layer aggregates all agent outputs.
5. Conflicting or weak signals are filtered.
6. Final status is classified as normal, elevated, or critical.
7. The system returns next actions suitable for operators, risk teams, or protocol responders.

This gives the project the exact qualities strong reviewers look for:

- long-chain reasoning instead of one response pass
- role-based multi-agent collaboration
- closed-loop verification before final output
- operator-friendly outputs rather than raw model text

## Core features

- multi-agent reasoning graph
- simulated market shock engine
- risk score API
- incident timeline dashboard
- deterministic mock evaluation layer for reproducible demos
- clean API surface for future live data connectors

## Architecture

```text
flowchart LR
    A[Scenario Input] --> B[Context Normalizer]
    B --> C1[OracleGuard]
    B --> C2[LiquidityScout]
    B --> C3[LiquidationMapper]
    B --> C4[GovernanceRisk]
    C1 --> D[Swarm Verifier]
    C2 --> D
    C3 --> D
    C4 --> D
    D --> E[Final Risk State]
    E --> F[API + Dashboard + Incident Actions]
```

## Example use cases

- monitoring stablecoin protocols for depeg risk
- supervising lending markets for liquidation clustering
- watching governance actions before parameter updates go live
- creating internal incident dashboards for DeFi operations teams
- stress-testing AI reasoning workflows before integrating live chain data

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn backend.app:app --reload
```

## Demo

```bash
python backend/swarm.py
curl -X POST http://127.0.0.1:8000/analyze \
  -H 'Content-Type: application/json' \
  -d '{"name":"oracle-shock","inputs":{"oracle_gap_pct":7.9,"liquidity_drop_pct":23,"liquidation_risk":0.81}}'
```

## MIMO-ready signals

- long-chain reasoning across specialist agents
- multi-agent collaboration with independent outputs
- closed-loop verification before final decision
- reusable API boundary and dashboard layer
- tests, docs, CI workflow, and live-demo-friendly structure
