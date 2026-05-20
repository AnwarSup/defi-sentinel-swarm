from backend.swarm import build_swarm, run_swarm
from backend.app import incidents, protocols, overview, acknowledge_incident, resolve_incident, OperatorActionBody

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


def test_operator_actions_update_status():
    ack = acknowledge_incident("INC-2401", OperatorActionBody(actor="tester", note="ack test"))
    assert ack["item"]["status"] == "acknowledged"
    res = resolve_incident("INC-2401", OperatorActionBody(actor="tester", note="resolve test"))
    assert res["item"]["status"] == "resolved"
