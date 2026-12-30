"""Runs after the agent. Writes the reward."""
import json
import os
import pathlib

app = pathlib.Path(os.environ.get("APP", "/app"))
out = pathlib.Path(os.environ.get("OUT", "/logs/verifier/reward.json"))

result = (app / "top.txt").read_text()
out.write_text(json.dumps({"reward": 1 if result else 0}))
