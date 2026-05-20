import json
from pathlib import Path
base = Path(__file__).resolve().parent.parent / "data"
summary = {}
for f in sorted(base.glob("*.json")):
    data = json.loads(f.read_text())
    if isinstance(data, list):
        summary[f.name] = len(data)
    else:
        summary[f.name] = list(data.keys())
print(json.dumps(summary, indent=2))
