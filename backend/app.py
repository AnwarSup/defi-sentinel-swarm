from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any
from .swarm import build_swarm, run_swarm

app = FastAPI(title='DeFi Sentinel Swarm', version='0.1.0')

class Scenario(BaseModel):
    name: str = 'baseline'
    inputs: Dict[str, Any] = {}

@app.get('/health')
def health():
    return {'ok': True, 'service': 'defi-sentinel-swarm'}

@app.post('/analyze')
def analyze(scenario: Scenario):
    swarm = build_swarm()
    return run_swarm(swarm, scenario.inputs | {'scenario': scenario.name})
