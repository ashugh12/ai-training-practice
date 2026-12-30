"""Runs after the agent. Writes the reward."""
import json
import os
import pathlib

app = pathlib.Path(os.environ.get("APP", "/app"))
out = pathlib.Path(os.environ.get("OUT", "/logs/verifier/reward.json"))

top = app / "top.txt"
result = top.read_text().strip() if top.exists() else ""
out.write_text(json.dumps({"reward": int(result == "lantern")}))
