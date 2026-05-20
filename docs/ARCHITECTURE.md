# Architecture: DeFi Sentinel Swarm

## System goal

Build a DeFi risk console that looks and behaves like a real internal operator tool instead of a thin AI wrapper.

## Components

### 1. Ingestion / Scenario input
Receives either:
- synthetic review scenarios
- future live on-chain metrics
- governance risk events
- liquidity and oracle anomaly signals

### 2. Agent swarm
Specialist agents inspect one shared context:
- OracleGuard
- LiquidityScout
- LiquidationMapper
- GovernanceRisk
- Verifier

### 3. Verification layer
Combines independent agent signals into:
- weighted risk score
- consensus agents
- final status
- next actions

### 4. Product surfaces
- API for machine-readable use
- dashboard for reviewers and operators
- incident dataset for realistic UX
- operator queue for workflow realism

## Current state

Current build uses seeded datasets and deterministic scoring so app is:
- reproducible
- demo-friendly
- screenshot-friendly
- easy to review quickly

## Next upgrades

- persistent storage
- alert streaming/websocket feed
- live data connectors
- incident acknowledgements persisted to DB
- protocol profile pages
- runbook detail pages
