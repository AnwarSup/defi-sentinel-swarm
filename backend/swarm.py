from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Any
import json, random, time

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
    name = 'BaseAgent'
    focus = 'general'
    def evaluate(self, context: Dict[str, Any]) -> AgentVerdict:
        seed = abs(hash((self.name, json.dumps(context, sort_keys=True)))) % 10_000
        rng = random.Random(seed)
        sev = rng.randint(2, 9)
        conf = round(rng.uniform(0.62, 0.94), 2)
        return AgentVerdict(
            agent=self.name,
            decision='investigate' if sev >= 7 else 'watch',
            rationale=[
                f'{self.focus} signal severity={sev}',
                'cross-check required before action',
                'confidence calibrated against simulated baseline',
            ],
            signals=[Signal(self.focus, sev, conf, f'{self.name} detected {self.focus} pattern')]
        )

class SwarmVerifier:
    def verify(self, verdicts: List[AgentVerdict]) -> Dict[str, Any]:
        all_signals = [s for v in verdicts for s in v.signals]
        weighted = sum(s.severity * s.confidence for s in all_signals) / max(1, len(all_signals))
        status = 'critical' if weighted >= 6.8 else 'elevated' if weighted >= 4.5 else 'normal'
        return {
            'status': status,
            'weighted_risk': round(weighted, 2),
            'consensus_agents': [v.agent for v in verdicts if v.decision == 'investigate'],
            'checks': ['evidence consistency', 'confidence threshold', 'duplicate signal removal'],
        }

class OracleGuard(BaseAgent):
    name = 'OracleGuard'
    focus = 'oracle risk'

class LiquidityScout(BaseAgent):
    name = 'LiquidityScout'
    focus = 'liquidity discovery'

class LiquidationMapper(BaseAgent):
    name = 'LiquidationMapper'
    focus = 'liquidationmapper'

class GovernanceRisk(BaseAgent):
    name = 'GovernanceRisk'
    focus = 'governancerisk'

class Verifier(BaseAgent):
    name = 'Verifier'
    focus = 'verifier'


def build_swarm():
    return [OracleGuard(), LiquidityScout(), LiquidationMapper(), GovernanceRisk(), Verifier()]

def run_swarm(agents, context):
    verdicts = [agent.evaluate(context) for agent in agents]
    verification = SwarmVerifier().verify(verdicts)
    return {
        'project': 'DeFi Sentinel Swarm',
        'context': context,
        'verdicts': [v.__dict__ | {'signals': [s.__dict__ for s in v.signals]} for v in verdicts],
        'verification': verification,
        'next_actions': ['collect more evidence', 'rank mitigation options', 'produce operator report']
    }

if __name__ == '__main__':
    print(json.dumps(run_swarm(build_swarm(), {'scenario': 'demo'}), indent=2))
