# DeFi Sentinel Swarm

**Multi-agent DeFi risk intelligence system for liquidity shocks, oracle anomalies, and liquidation cascades.**

## Why this exists

DeFi Sentinel Swarm demonstrates production-style agentic AI: multiple specialist agents reason over one scenario, produce independent verdicts, then pass through closed-loop verification. Built as a flagship portfolio project for advanced model-access programs.

## Domain

DeFi risk + autonomous monitoring

## Agent swarm

- **OracleGuard**
- **LiquidityScout**
- **LiquidationMapper**
- **GovernanceRisk**
- **Verifier**

## Core features

- multi-agent reasoning graph
- simulated market shock engine
- risk score API
- incident timeline dashboard

## Architecture

```mermaid
flowchart LR
    A[Scenario Input] --> B[Agent Swarm]
    B --> C[Independent Verdicts]
    C --> D[Swarm Verifier]
    D --> E[Risk / Action Plan]
    E --> F[Dashboard + API]
```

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
```

## MIMO-ready signals

- Long-chain reasoning across specialist agents
- Multi-agent collaboration with independent outputs
- Closed-loop verification before final decision
- Clean tests, API boundary, dashboard placeholder, CI workflow
