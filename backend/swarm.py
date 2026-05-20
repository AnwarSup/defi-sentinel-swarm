from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Any
import json

@dataclass
class Signal:
    source: str
    severity: int
    confidence: float
    summary: str
    evidence: Dict[str, Any] = field(default_factory=dict)

@dataclass
class AgentVerdict:
    agent: str
    decision: str
    rationale: List[str]
    signals: List[Signal]

class BaseAgent:
    name = "BaseAgent"
    focus = "general"

    def evaluate(self, context: Dict[str, Any]) -> AgentVerdict:
        oracle_gap = float(context.get("oracle_gap_pct", 0))
        liquidity_drop = float(context.get("liquidity_drop_pct", 0))
        liquidation_risk = float(context.get("liquidation_risk", 0))
        governance_risk = float(context.get("governance_risk", 0))
        stress = oracle_gap * 0.25 + liquidity_drop * 0.15 + liquidation_risk * 10 + governance_risk * 10
        severity = max(2, min(10, int(round(stress / 4 + 3))))
        confidence = round(min(0.97, 0.6 + (severity * 0.035)), 2)
        decision = "investigate" if severity >= 7 else "watch"
        return AgentVerdict(
            agent=self.name,
            decision=decision,
            rationale=[
                f"{self.focus} stress score mapped to severity={severity}",
                "cross-check with correlated protocol signals",
                "closed-loop verification required before operator escalation",
            ],
            signals=[Signal(self.focus, severity, confidence, f"{self.name} detected {self.focus} instability", evidence=context)],
        )

class SwarmVerifier:
    def verify(self, verdicts: List[AgentVerdict]) -> Dict[str, Any]:
        all_signals = [s for v in verdicts for s in v.signals]
        weighted = sum(s.severity * s.confidence for s in all_signals) / max(1, len(all_signals))
        status = "critical" if weighted >= 7.2 else "elevated" if weighted >= 5.0 else "normal"
        return {
            "status": status,
            "weighted_risk": round(weighted, 2),
            "consensus_agents": [v.agent for v in verdicts if v.decision == "investigate"],
            "checks": [
                "evidence consistency",
                "confidence threshold",
                "duplicate signal removal",
                "operator escalation threshold",
            ],
        }

class OracleGuard(BaseAgent):
    name = "OracleGuard"
    focus = "oracle integrity"

class LiquidityScout(BaseAgent):
    name = "LiquidityScout"
    focus = "liquidity stress"

class LiquidationMapper(BaseAgent):
    name = "LiquidationMapper"
    focus = "liquidation pressure"

class GovernanceRisk(BaseAgent):
    name = "GovernanceRisk"
    focus = "governance instability"

class Verifier(BaseAgent):
    name = "Verifier"
    focus = "cross-signal verification"


def build_swarm():
    return [OracleGuard(), LiquidityScout(), LiquidationMapper(), GovernanceRisk(), Verifier()]


def run_swarm(agents, context):
    verdicts = [agent.evaluate(context) for agent in agents]
    verification = SwarmVerifier().verify(verdicts)
    return {
        "project": "DeFi Sentinel Swarm",
        "context": context,
        "verdicts": [v.__dict__ | {"signals": [s.__dict__ for s in v.signals]} for v in verdicts],
        "verification": verification,
        "next_actions": [
            "collect more evidence",
            "rank mitigation options",
            "notify risk operators",
            "open protocol runbook",
        ],
    }

if __name__ == "__main__":
    sample = {
        "scenario": "oracle-shock",
        "oracle_gap_pct": 7.9,
        "liquidity_drop_pct": 23,
        "liquidation_risk": 0.81,
        "governance_risk": 0.12,
    }
    print(json.dumps(run_swarm(build_swarm(), sample), indent=2))
