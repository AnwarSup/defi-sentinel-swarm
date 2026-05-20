# DeFi Sentinel Swarm

**Multi-agent DeFi risk intelligence system for liquidity shocks, oracle anomalies, governance attacks, and liquidation cascades.**

## Product positioning

DeFi Sentinel Swarm is an operator-facing AI risk console for DeFi teams. It monitors protocol stress, synthesizes fragmented signals through a specialist agent swarm, and produces verified incident outputs that look usable by an actual risk or operations desk.

This repo is intentionally built to feel far closer to a product than a toy demo:
- domain-specific incidents
- protocol coverage across chains
- operator queue and incident lifecycle
- FastAPI backend
- dashboard frontend
- seeded data for believable review flows
- test coverage and CI structure

## Core problem solved

DeFi incidents rarely emerge from one clean signal. Real damage usually happens when multiple weak warnings align: oracle drift, shrinking liquidity, governance risk, liquidation pressure, bridge outflows, and unstable treasury conditions.

DeFi Sentinel Swarm solves that by turning noisy multi-source signals into a verified operator-ready risk view.

## Agent swarm

- **OracleGuard** — oracle integrity and price deviation
- **LiquidityScout** — liquidity fragility and pool exits
- **LiquidationMapper** — liquidation clustering and cascade mapping
- **GovernanceRisk** — parameter and governance instability
- **Verifier** — closed-loop verification and confidence calibration

## Core logic flow

1. ingest risk scenario or live protocol context
2. route same context into specialist agents
3. produce severity, confidence, rationale, evidence
4. merge outputs in verifier stage
5. classify incident state
6. return recommended next operator actions

## Product surfaces

- `/health` — service health
- `/api/v1/overview` — dashboard summary metrics
- `/api/v1/protocols` — monitored protocols
- `/api/v1/incidents` — live incidents
- `/api/v1/incidents/{id}` — incident detail
- `/api/v1/operators/queue` — operator action queue
- `/api/v1/analyze` — swarm analysis endpoint
- `/app` — browser dashboard

## Demo run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --host 0.0.0.0 --port 8011
```

Open:
- dashboard: `http://127.0.0.1:8011/app`
- health: `http://127.0.0.1:8011/health`

## Example analysis

```bash
curl -X POST http://127.0.0.1:8011/api/v1/analyze \
  -H 'Content-Type: application/json' \
  -d @payload.json
```

Sample `payload.json`:

```json
{
  "name": "oracle-shock",
  "inputs": {
    "oracle_gap_pct": 7.9,
    "liquidity_drop_pct": 23,
    "liquidation_risk": 0.81,
    "governance_risk": 0.12
  }
}
```

## Why this feels production-ish

- domain-shaped API, not generic placeholder JSON
- incident lifecycle and operator queue
- richer seeded datasets and protocol coverage
- deterministic demo behavior for screenshots and review
- clean path to live data connectors later
