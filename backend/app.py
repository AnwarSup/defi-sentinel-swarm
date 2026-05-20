from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pathlib import Path
import json
from typing import Dict, Any, Optional
from .swarm import build_swarm, run_swarm

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

app = FastAPI(title="DeFi Sentinel Swarm", version="0.3.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/app", StaticFiles(directory=str(BASE_DIR / "frontend"), html=True), name="frontend")

class Scenario(BaseModel):
    name: str = "baseline"
    inputs: Dict[str, Any] = Field(default_factory=dict)

class OperatorActionBody(BaseModel):
    actor: str = "ops-bot"
    note: Optional[str] = None


def load_json(name: str):
    with open(DATA_DIR / name, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(name: str, data):
    with open(DATA_DIR / name, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def sync_queue_from_incidents(incidents):
    queue = []
    for item in incidents:
        if item["status"] == "resolved":
            continue
        queue.append({
            "incident_id": item["id"],
            "protocol": item["protocol"],
            "severity": item["severity"],
            "status": item["status"],
            "age_minutes": 90,
            "owner": item["owner"],
            "sla_risk": "high" if item["severity"] == "critical" else "medium" if item["severity"] == "elevated" else "low",
            "next_action": item["recommended_action"],
        })
    save_json("operator_queue.json", queue)
    return queue


@app.get("/health")
def health():
    return {"ok": True, "service": "defi-sentinel-swarm", "version": "0.3.0", "frontend": "/app"}


@app.get("/api/v1/overview")
def overview():
    return load_json("overview.json")


@app.get("/api/v1/protocols")
def protocols(chain: Optional[str] = None, risk_level: Optional[str] = None):
    items = load_json("protocols.json")
    if chain:
        items = [x for x in items if x["chain"] == chain]
    if risk_level:
        items = [x for x in items if x["risk_level"] == risk_level]
    return {"items": items, "count": len(items)}


@app.get("/api/v1/incidents")
def incidents(status: Optional[str] = None, severity: Optional[str] = None, protocol: Optional[str] = None):
    items = load_json("incidents.json")
    if status:
        items = [x for x in items if x["status"] == status]
    if severity:
        items = [x for x in items if x["severity"] == severity]
    if protocol:
        items = [x for x in items if x["protocol_slug"] == protocol]
    return {"items": items, "count": len(items)}


@app.get("/api/v1/incidents/{incident_id}")
def incident_detail(incident_id: str):
    items = load_json("incidents.json")
    for item in items:
        if item["id"] == incident_id:
            return item
    raise HTTPException(status_code=404, detail="incident not found")


@app.get("/api/v1/operators/queue")
def operator_queue(status: Optional[str] = None):
    items = load_json("operator_queue.json")
    if status:
        items = [x for x in items if x["status"] == status]
    return {"items": items, "count": len(items)}


@app.post("/api/v1/operators/incidents/{incident_id}/ack")
def acknowledge_incident(incident_id: str, body: OperatorActionBody):
    items = load_json("incidents.json")
    found = None
    for item in items:
        if item["id"] == incident_id:
            item["status"] = "acknowledged"
            item["owner"] = body.actor
            item.setdefault("timeline", []).append({
                "ts": "2026-05-20T11:30:00Z",
                "event": "Incident acknowledged",
                "actor": body.actor,
                "note": body.note or "Acknowledged by operator",
            })
            found = item
            break
    if not found:
        raise HTTPException(status_code=404, detail="incident not found")
    save_json("incidents.json", items)
    sync_queue_from_incidents(items)
    return {"ok": True, "item": found}


@app.post("/api/v1/operators/incidents/{incident_id}/resolve")
def resolve_incident(incident_id: str, body: OperatorActionBody):
    items = load_json("incidents.json")
    found = None
    for item in items:
        if item["id"] == incident_id:
            item["status"] = "resolved"
            item["owner"] = body.actor
            item.setdefault("timeline", []).append({
                "ts": "2026-05-20T11:45:00Z",
                "event": "Incident resolved",
                "actor": body.actor,
                "note": body.note or "Resolved by operator",
            })
            found = item
            break
    if not found:
        raise HTTPException(status_code=404, detail="incident not found")
    save_json("incidents.json", items)
    sync_queue_from_incidents(items)
    return {"ok": True, "item": found}


@app.post("/api/v1/analyze")
def analyze(scenario: Scenario):
    swarm = build_swarm()
    return run_swarm(swarm, scenario.inputs | {"scenario": scenario.name})
