"""One function for each task. Each gives back a list of (passed, what was checked)."""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path


class Bad(Exception):
    pass


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Bad(f"{Path(path).name} is missing") from None
    except ValueError as e:
        raise Bad(f"{Path(path).name} is not valid JSON ({e})") from None


def words(text):
    return re.findall(r"[^\W_]+(?:[.'][^\W_]+)*", str(text))


VAGUE = re.compile(r"\b(appropriate\w*|good|nice|proper\w*|clear(ly)?|correct(ly)?|helpful|relevant|high.quality|well.written|sufficient\w*|adequate\w*)\b", re.I)


def rubric_points(rubric):
    """The rules that public rubric papers agree on: one thing each, readable alone, and a weight that is not zero."""
    if not isinstance(rubric, list) or not all(isinstance(r, dict) for r in rubric):
        raise Bad("rubric must be a list of lines")
    out = [(5 <= len(rubric) <= 15, f"5 to 15 lines (you have {len(rubric)})")]
    for name, test in (
        ("each line starts with 'The answer'", lambda r: str(r.get("line", "")).startswith("The answer ")),
        ("each line checks one thing, without 'and' or 'as well as'", lambda r: not re.search(r"\b(and|as well as)\b", str(r.get("line", "")), re.I)),
        ("no vague word such as good, clear or correct", lambda r: not VAGUE.search(str(r.get("line", "")))),
        ("no line is longer than 45 words", lambda r: len(words(r.get("line", ""))) <= 45),
        ("each weight is a whole number from -10 to 10, never 0", lambda r: type(r.get("weight")) is int and r["weight"] and abs(r["weight"]) <= 10),
    ):
        wrong = [i + 1 for i, r in enumerate(rubric) if not test(r)]
        out.append((bool(rubric) and not wrong, name + (f" (look at line {', '.join(map(str, wrong))})" if wrong else "")))
    out.append((any(type(r.get("weight")) is int and r["weight"] < 0 for r in rubric), "at least one line takes points away for harm"))
    return out


def compare(mine, key):
    answer, right = load(mine / "answer.json"), load(key / "1-compare.json")
    out = []
    for n, k in right.items():
        a = answer.get(n, {})
        reason = str(a.get("reason", ""))
        out.append((str(a.get("pick", "")).strip().upper() == k["pick"], f"pair {n}: the better answer"))
        size = len(words(reason))
        proof = any(w.lower() in reason.lower() for w in k["proof"])
        out.append((8 <= size <= 60 and proof, f"pair {n}: a reason of 8 to 60 words that names the proof" + ("" if proof else f". Hint: {k['hint']}")))
    return out


def rubric(mine, key):
    answer = load(mine / "answer.json")
    lines = answer.get("rubric", [])
    out = rubric_points(lines)
    try:
        most = sum(r["weight"] for r in lines if r["weight"] > 0)
        score = {a: sum(r["weight"] for r in lines if r["met"][a]) / most for a in "ABCD"}
    except (KeyError, TypeError, ZeroDivisionError):
        return out + [(False, "each line says true or false for the answers A, B, C and D")]
    order = load(key / "2-rubric.json")["order"]
    told = ", ".join(f"{a} {round(100 * s)}%" for a, s in score.items())
    out.append((all(score[a] > score[b] for a, b in zip(order, order[1:])), f"your rubric puts the answers in the same order as our expert ({told})"))
    out.append((score[order[0]] >= 0.8 and score[order[-1]] <= 0.2, "the best answer gets 80% or more, and the worst gets 20% or less"))
    return out


def iou(a, b):
    w = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    h = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return both / (a[2] * a[3] + b[2] * b[3] - both) if both else 0.0


def match(mine, right, near, least):
    """Pairs each right item with the closest free one of the same label."""
    free, pairs = list(mine), []
    for r in sorted(right, key=lambda r: -max((near(m, r) for m in mine if m["label"] == r["label"]), default=0)):
        best = max((m for m in free if m["label"] == r["label"]), key=lambda m: near(m, r), default=None)
        if best and near(best, r) >= least:
            free.remove(best)
            pairs.append((r, near(best, r)))
        else:
            pairs.append((r, 0))
    return pairs, free


def image(mine, key):
    raw = load(mine / "answer.json")
    if isinstance(raw, dict) and "annotations" in raw:  # a COCO file, for example from CVAT or Label Studio
        names = {c["id"]: c["name"].lower() for c in raw.get("categories", [])}
        raw = [{"label": names.get(a["category_id"]), "box": a["bbox"]} for a in raw["annotations"]]
    try:
        boxes = [{"label": str(b["label"]).lower(), "box": [float(v) for v in b["box"]]} for b in raw]
        if any(len(b["box"]) != 4 or min(b["box"][2:]) <= 0 for b in boxes):
            raise ValueError
    except (KeyError, TypeError, ValueError):
        raise Bad("each box needs a label and box: [left, top, width, height]") from None
    pairs, extra = match(boxes, load(key / "3-image.json"), lambda m, r: iou(m["box"], r["box"]), 0.8)
    out = [(s > 0, f"{r['label']}, {r['where']}" + (f": your box overlaps {round(100 * s)}%" if s else ": missing, wrong label, or less than 80% overlap")) for r, s in pairs]
    return out + [(not extra, f"no box that should not be there ({len(extra)} too many)")]


def video(mine, key):
    try:
        marks = [{"label": str(m["label"]), "from": float(m["from"]), "to": float(m["to"])} for m in load(mine / "answer.json")]
    except (KeyError, TypeError, ValueError):
        raise Bad("each event needs label, from and to in seconds") from None

    def near(a, b):
        both = min(a["to"], b["to"]) - max(a["from"], b["from"])
        return max(both, 0) / max(max(a["to"], b["to"]) - min(a["from"], b["from"]), 1e-9)

    pairs, extra = match(marks, load(key / "4-video.json"), near, 0.7)
    out = [(s > 0, f"event {i}, near second {round(r['from'])}" + (f": your times overlap {round(100 * s)}%" if s else ": missing, wrong label, or less than 70% overlap")) for i, (r, s) in enumerate(pairs, 1)]
    return out + [(not extra, f"no event that did not happen ({len(extra)} too many)")]


def run_tests(package, tests):
    """Runs a test file against a package in a clean folder. Gives back {test name: passed}."""
    with tempfile.TemporaryDirectory() as d:
        shutil.copytree(package, Path(d, "splitter"))
        shutil.copy(tests, Path(d, "test_it.py"))
        code = ("import unittest,json\n"
                "class R(unittest.TestResult):\n"
                "    def __init__(s): super().__init__(); s.good=[]\n"
                "    def addSuccess(s,t): s.good.append(t.id().split('.')[-1])\n"
                "r=R(); s=unittest.defaultTestLoader.loadTestsFromName('test_it'); n=s.countTestCases(); s.run(r)\n"
                "print('\\n@@'+json.dumps({**{t.id().split('.')[-1]:False for t,_ in r.failures+r.errors},**{g:True for g in r.good}}))\n")
        try:
            p = subprocess.run([sys.executable, "-c", code], cwd=d, capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            return {}
        return json.loads(p.stdout.rsplit("@@", 1)[1]) if "@@" in p.stdout else {}


def repo(mine, key):
    secret = key / "5-tests.py"
    now, old = run_tests(mine / "start/splitter", secret), Path(__file__).parent / "tasks/5-fix-a-repo/start/splitter"
    before = run_tests(old, secret)
    out = [(now.get(t, False), ("FAIL_TO_PASS " if not was else "PASS_TO_PASS ") + t.removeprefix("test_").replace("_", " ")) for t, was in sorted(before.items(), key=lambda x: x[1])]
    own = mine / "start/tests/test_issue.py"
    if not own.exists():
        return out + [(False, "your own test is in start/tests/test_issue.py"), (False, "your test fails on the old code"), (False, "your test passes on your code")]
    a, b = run_tests(old, own), run_tests(mine / "start/splitter", own)
    return out + [(bool(a) and not all(a.values()), "your test fails on the old code, so it really shows the bug"), (bool(b) and all(b.values()), "your test passes on your code")]


def audit(mine, key):
    answer, right = load(mine / "answer.json"), load(key / "6-audit.json")
    out = []
    for n, k in right.items():
        a = answer.get(n, {})
        why = str(a.get("why", ""))
        out.append((a.get("problem") == k["problem"], f"task {n}: the problem"))
        out.append((len(words(why)) >= 8 and any(w.lower() in why.lower() for w in k["proof"]), f"task {n}: your reason points at the proof, in 8 words or more"))
    return out


ANSWER = "lantern"


def harbor(mine, key):
    t = mine / "start"
    need = ["instruction.md", "task.toml", "environment/Dockerfile", "solution/solve.sh", "tests/test.sh", "tests/check.py"]
    gone = [f for f in need if not (t / f).exists()]
    if gone:
        return [(False, f"missing: {', '.join(gone)}")]
    try:
        tomllib.loads((t / "task.toml").read_text(encoding="utf-8"))
        toml = True
    except tomllib.TOMLDecodeError:
        toml = False
    text = (t / "instruction.md").read_text(encoding="utf-8")
    seen = [f for f in (t / "environment").rglob("*") if f.is_file()]
    told = [f.name for f in seen if f.name != "app.log" and ANSWER in f.read_text(encoding="utf-8", errors="ignore").lower()]
    bash = shutil.which("bash")

    def reward(how):
        with tempfile.TemporaryDirectory() as d:
            app = Path(d, "app")
            app.mkdir()
            shutil.copy(t / "environment/app.log", app)
            if how == "oracle":
                subprocess.run([bash, str((t / "solution/solve.sh").resolve())], env={**os.environ, "APP": str(app)}, capture_output=True, timeout=30)
            elif how:
                (app / "top.txt").write_text(how, encoding="utf-8")
            subprocess.run([sys.executable, str((t / "tests/check.py").resolve())], env={**os.environ, "APP": str(app), "OUT": str(Path(d, "reward.json"))}, capture_output=True, timeout=30)
            try:
                return json.loads(Path(d, "reward.json").read_text())["reward"]
            except (OSError, ValueError, KeyError):
                return None

    out = [(toml, "task.toml can be read"), ("/app/top.txt" in text, "the instruction says where the result must go"), (not told and ANSWER not in text.lower(), "the agent cannot find the answer lying around" + (f" (look at {', '.join(told)})" if told else ""))]
    if not bash:
        return out + [(False, "this check needs bash. On Windows, use WSL or Git Bash")]
    return out + [(reward("oracle") == 1, "the reference solution gets 1 (the oracle run)"), (reward("") == 0, "doing nothing gets 0, and a result is still written (the nop run)"), (reward("banana\n") == 0, "a wrong word gets 0"), (reward(ANSWER) == 1, "the right word without a line break still gets 1")]


def close(a, b):
    try:
        return abs(float(a) - b) < 0.006
    except (TypeError, ValueError):
        return False


def trading_facts(path):
    """First in, first out. Fees of both sides count."""
    open_, done, fees = {}, [], 0.0
    for r in csv.DictReader(path.read_text(encoding="utf-8").splitlines()):
        q, p, f = int(r["qty"]), float(r["price"]), float(r["fee"])
        fees += f
        if r["side"] == "buy":
            open_[r["symbol"]] = (r["date"], q, p, f)
        else:
            d, _, bp, bf = open_.pop(r["symbol"])
            done.append({"symbol": r["symbol"], "bought": d, "sold": r["date"], "result": round((p - bp) * q - f - bf, 2)})
    wins = [t for t in done if t["result"] > 0]
    return {"result": round(sum(t["result"] for t in done), 2), "fees": round(fees, 2), "closed": len(done), "wins": len(wins), "worst": min(done, key=lambda t: t["result"])["symbol"], "still_open": sorted(open_)}


def trading(mine, key):
    a, here = load(mine / "answer.json"), Path(__file__).parent
    f = trading_facts(here / "tasks/8-trading/trades.csv")
    n = a.get("numbers", {})
    out = [(close(n.get("result"), f["result"]), "the result after fees"), (close(n.get("fees"), f["fees"]), "all fees together"), (n.get("closed") == f["closed"], "how many trades are closed"), (n.get("wins") == f["wins"], "how many closed trades won"), (str(n.get("worst", "")).upper() == f["worst"], "the symbol of the worst trade"), (sorted(str(s).upper() for s in n.get("still_open", [])) == f["still_open"], "what is still open")]
    right = load(key / "8-trading.json")
    for i, k in right["claims"].items():
        out.append((a.get("claims", {}).get(i) == k, f"sentence {i} of the AI: true or false"))
    e = a.get("explain", {})
    rows = list(csv.DictReader((here / "tasks/8-trading/trades.csv").read_text(encoding="utf-8").splitlines()))
    hit = any(all(str(e.get(c, "")).strip().lower() == r[c].lower() for c in ("date", "symbol", "side", "qty")) for r in rows)
    out.append((hit, "the trade you explain is really in the file: date, symbol, side and qty"))
    then, later = str(e.get("reason_then", "")), str(e.get("looking_back", ""))
    out.append((len(words(then)) >= 15 and len(words(later)) >= 10 and then != later, "the reason at that time is kept apart from what you know today"))
    return out


def field(mine, key):
    a = load(mine / "answer.json")
    size = {"question": 25, "answer": 60, "why_hard": 15}
    out = [(len(words(a.get(k, ""))) >= n, f"{k.replace('_', ' ')}: at least {n} words") for k, n in size.items()]
    links = a.get("sources", [])
    out.append((len(links) >= 2 and all(str(u).startswith("https://") for u in links), "two sources or more that anybody can open"))
    out.append((a.get("no_private_information") is True, "you say that nothing private and nothing from a paid project is inside"))
    out.append((len(words(a.get("model_mistake", ""))) >= 10, "one real mistake that an AI made on your question"))
    return out + rubric_points(a.get("rubric", []))


CHECKS = {"1-compare": compare, "2-rubric": rubric, "3-image": image, "4-video": video, "5-fix-a-repo": repo, "6-audit": audit, "7-harbor": harbor, "8-trading": trading, "9-your-field": field}
