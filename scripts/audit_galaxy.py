"""Collect public Galaxy tool inventories; never infer database readiness."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

import yaml

ROOT = Path(__file__).resolve().parents[1]
SERVERS = ["https://usegalaxy.eu", "https://usegalaxy.org", "https://usegalaxy.org.au"]
ALIASES = {"iphop": ["iphop_predict"], "genomad": ["genomad_end_to_end"], "checkv": ["checkv_end_to_end"]}

def normalize(value):
    return re.sub(r"[^a-z0-9]", "", str(value).lower())

def flatten(items):
    for item in items:
        if not isinstance(item, dict):
            continue
        if item.get("id") and item.get("model_class") != "ToolSection":
            yield item
        for key in ("elems", "tools"):
            if isinstance(item.get(key), list):
                yield from flatten(item[key])

def main():
    catalogue = yaml.safe_load((ROOT / "data/tools.yaml").read_text())
    report = {"checked_at": datetime.now(timezone.utc).isoformat(), "servers": {}, "tools": {key: [] for key in catalogue}}
    for server in SERVERS:
        try:
            request = Request(server + "/api/tools?in_panel=false", headers={"User-Agent": "OmicsRoute catalogue audit"})
            with urlopen(request, timeout=60) as response:
                payload = json.load(response)
            if not isinstance(payload, list):
                raise ValueError("Unexpected Galaxy API response")
            tools = list(flatten(payload))
            if not tools:
                raise ValueError("Empty tool inventory")
            report["servers"][server] = {"status": "success", "tool_count": len(tools)}
            for key in catalogue:
                names = {normalize(key), *map(normalize, ALIASES.get(key, []))}
                for tool in tools:
                    tool_id = str(tool["id"])
                    parts = tool_id.split("/")
                    short = parts[-2] if len(parts) >= 5 else tool_id
                    if normalize(short) not in names:
                        continue
                    report["tools"][key].append({"server": server, "tool_id": tool_id, "version": tool.get("version"), "database_status": "unverified", "match_method": "exact_id_or_alias"})
        except Exception as exc:
            report["servers"][server] = {"status": "error", "error": str(exc)}
    path = ROOT / "data/galaxy_inventory.json"
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if not any(x["status"] == "success" for x in report["servers"].values()):
        raise SystemExit("All Galaxy inventory requests failed")

if __name__ == "__main__":
    main()
