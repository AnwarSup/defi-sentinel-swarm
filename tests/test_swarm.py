from backend.swarm import build_swarm, run_swarm
from backend.app import incidents, protocols, overview

def test_swarm_returns_status():
    result = run_swarm(build_swarm(), {
        "scenario": "unit-test",
        "oracle_gap_pct": 7.1,
        "liquidity_drop_pct": 22,
        "liquidation_risk": 0.7,
        "governance_risk": 0.1,
    })
    assert result["verification"]["status"] in {"normal", "elevated", "critical"}
    assert len(result["verdicts"]) >= 3


def test_api_data_loaders():
    assert overview()["active_incidents"] >= 1
    assert incidents()["count"] >= 1
    assert protocols()["count"] >= 1
