from backend.swarm import build_swarm, run_swarm

def test_swarm_returns_status():
    result = run_swarm(build_swarm(), {'scenario': 'unit-test'})
    assert result['verification']['status'] in {'normal', 'elevated', 'critical'}
    assert len(result['verdicts']) >= 3
