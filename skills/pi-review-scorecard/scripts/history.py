"""Local Pi Review history. Store run metrics and parent decisions, never transcripts."""

import argparse
import json
import math
import os
import re
import sqlite3
import sys
from collections import defaultdict
from contextlib import closing
from pathlib import Path
from statistics import median
from uuid import UUID

ROOT = Path(f"/tmp/pi-subagents-uid-{os.getuid()}/async-subagent-runs")
STATE = Path.home() / ".local/state/pi-review"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def receipt(key):
    require(str(UUID(key)) == key, "Expected a full run UUID")
    data = json.loads((ROOT / key / "status.json").read_text())
    require(data["runId"] == key, "Receipt ID mismatch")
    return data


def reviewer(key, parent):
    data = receipt(key)
    (step,) = data["steps"]
    require(
        data["mode"] == "single"
        and step["agent"] == "reviewer"
        and data["parentWorkflowRunId"] == parent,
        "Not a reviewer in this workflow",
    )
    status = data["state"]
    require(status in {"complete", "failed", "stopped"}, "Run not final")
    if data.get("timedOut") or step.get("timedOut"):
        status = "timeout"
    model = step.get("resolvedModel")
    if model:
        route = f"{model['provider']}/{model['model']}:{step['thinking']}"
    else:
        require(status != "complete", "Missing observed reviewer model")
        route = step.get("requestedModel") or step.get("launchModel") or ""
    require(re.fullmatch(r"[\w./-]+:[\w-]+", route), "Invalid model route")
    seconds = (data["endedAt"] - data["startedAt"]) / 1000
    cost = (data.get("totalCost") or {}).get("costUsd")
    require(
        seconds >= 0 and (cost is None or math.isfinite(cost) and cost >= 0),
        "Invalid metrics",
    )
    run = dict(id=key, model=route, status=status, seconds=seconds, cost=cost)
    if not model:
        run["requested_only"] = True
    return run


def roster(key):
    data = receipt(key)
    require(
        data["mode"] == "workflow" and data.get("endedAt"),
        "Expected a finished workflow",
    )
    runs = [reviewer(s["runId"], key) for s in data["steps"]]
    require(
        1 <= len(runs) <= 10 and len({r["id"] for r in runs}) == len(runs),
        "Invalid roster",
    )
    return runs


def whole_diff(run):
    path = Path(receipt(run["id"])["sessionFile"])
    require(
        path.is_absolute() and path.name == "session.jsonl", "Missing child transcript"
    )
    with path.open() as stream:
        for line in stream:
            entry = json.loads(line)
            require(isinstance(entry, dict), "Invalid transcript entry")
            message = entry.get("message", {})
            require(isinstance(message, dict), "Invalid transcript message")
            if message.get("role") == "user":
                return "entire diff" in str(message["content"]).lower()
    return False


def recover(db):
    added = skipped = 0
    for path in ROOT.glob("*/status.json"):
        try:
            data = json.loads(path.read_text())
            require(isinstance(data, dict), "Invalid workflow receipt")
            steps = data.get("steps") or []
            if data["mode"] != "workflow" or len(steps) not in (3, 4, 5):
                continue
            if not all(s["agent"] == "reviewer" for s in steps):
                continue
            key = path.parent.name
            runs = roster(key)
            if not all(whole_diff(r) for r in runs):
                skipped += 1
                continue
            with db:
                added += db.execute(
                    "INSERT OR IGNORE INTO passes(id,runs) VALUES (?,?)",
                    (key, json.dumps(runs)),
                ).rowcount
        except (OSError, KeyError, TypeError, ValueError):
            skipped += 1
    print(
        f"{added} new whole-diff workflows; {skipped} unmatched or incomplete candidates"
    )


def validate(rows, runs):
    require(isinstance(rows, list) and len(rows) <= 500, "Expected a list of findings")
    complete = {r["id"][:8] for r in runs if r["status"] == "complete"}
    require(
        complete and len({r["id"][:8] for r in runs}) == len(runs),
        "No results or ambiguous IDs",
    )
    seen = set()
    for row in rows:
        require(
            isinstance(row, list) and len(row) == 4,
            "Expected [key, verdict, severity, reporters]",
        )
        name, verdict, severity, reporters = row
        require(
            re.fullmatch(r"[a-z0-9-]{1,48}", name) and name not in seen,
            "Invalid or duplicate key",
        )
        seen.add(name)
        require(verdict in ("confirmed", "disproved", "unknown"), "Invalid verdict")
        require(severity in ("P0", "P1", "P2", "P3", "?"), "Invalid severity")
        require(
            isinstance(reporters, list)
            and reporters
            and len(reporters) == len(set(reporters))
            and set(reporters) <= complete,
            "Expected distinct completed run prefixes",
        )


def scorecard(db, key, runs, decision):
    saved = db.execute("SELECT runs,decision FROM passes WHERE id=?", (key,)).fetchone()
    require(
        saved and json.loads(saved[0]) == runs and saved[1] == decision,
        "Scorecard read-back failed",
    )
    rows = json.loads(saved[1])["findings"]
    print(
        "| Reviewer | Status | Confirmed | Solo | Disproved | Unknown | Time | Est. USD |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|")
    for run in runs:
        claims = [row for row in rows if run["id"][:8] in row[3]]
        confirmed = [row for row in claims if row[1] == "confirmed"]
        counts = [
            len(confirmed),
            sum(len(row[3]) == 1 for row in confirmed),
            sum(row[1] == "disproved" for row in claims),
            sum(row[1] == "unknown" for row in claims),
        ]
        values = list(map(str, counts)) if run["status"] == "complete" else ["-"] * 4
        cost = "-" if run["cost"] is None else f"{run['cost']:.4f}"
        label = run["model"] + (" (requested)" if run.get("requested_only") else "")
        cells = [label, run["status"], *values, f"{run['seconds']:.1f}s", cost]
        print("| " + " | ".join(cells) + " |")
    print(f"\nSCORECARD SAVED {key}: {len(rows)} distinct findings")


def record(db, args):
    old = db.execute(
        "SELECT runs,decision FROM passes WHERE id=?", (args.id,)
    ).fetchone()
    runs = json.loads(old[0]) if old else roster(args.id)
    if args.command == "show":
        print(
            json.dumps([runs, json.loads(old[1]) if old and old[1] else None], indent=2)
        )
        return
    if args.command == "metrics":
        with db:
            db.execute(
                "INSERT OR IGNORE INTO passes(id,runs) VALUES (?,?)",
                (args.id, json.dumps(runs)),
            )
        print(args.id, "run metrics stored")
        return
    rows = json.load(sys.stdin)
    validate(rows, runs)
    require(
        re.fullmatch(r"[a-f0-9]{8}(,[a-f0-9]{8}){0,19}|current", args.source),
        "Invalid source",
    )
    decision = json.dumps(dict(source=args.source, findings=rows), sort_keys=True)
    with db:
        db.execute(
            "INSERT OR IGNORE INTO passes(id,runs) VALUES (?,?)",
            (args.id, json.dumps(runs)),
        )
        result = db.execute(
            "UPDATE passes SET decision=? WHERE id=? AND "
            "(decision IS NULL OR decision=? OR ?)",
            (decision, args.id, decision, args.replace),
        )
        require(
            result.rowcount == 1, "Decision differs; inspect with show before --replace"
        )
    scorecard(db, args.id, runs, decision)


def ratio(n, d):
    return f"{n / d:.1%}" if d else "-"


def report(db):
    groups = defaultdict(list)
    passes = checked = bugs = 0
    for runs, decision in db.execute("SELECT runs,decision FROM passes"):
        passes += 1
        checked += bool(decision)
        rows = json.loads(decision)["findings"] if decision else []
        bugs += sum(row[1] == "confirmed" for row in rows)
        for run in json.loads(runs):
            groups[run["model"]].append((run, decision is not None, rows))
    print(
        f"{checked}/{passes} workflows adjudicated; {bugs} confirmed findings across passes"
    )
    print(
        "model done/runs completion timeouts median_s scored_done confirmed disproved unknown accept false_positive solo solo/pass P0-1 ungraded est_USD/confirmed"
    )
    for model, entries in sorted(groups.items()):
        done = [r["seconds"] for r, _, _ in entries if r["status"] == "complete"]
        timeouts = sum(r["status"] == "timeout" for r, _, _ in entries)
        scored = [(r, rows) for r, checked_run, rows in entries if checked_run]
        count = sum(r["status"] == "complete" for r, _ in scored)
        claims = [row for r, rows in scored for row in rows if r["id"][:8] in row[3]]
        accepted = [row for row in claims if row[1] == "confirmed"]
        yes = len(accepted)
        no = sum(row[1] == "disproved" for row in claims)
        solo = sum(len(row[3]) == 1 for row in accepted)
        costs = [r["cost"] for r, _ in scored]
        price = f"{sum(costs) / yes:.4f}" if yes and None not in costs else "-"
        print(
            model,
            f"{len(done)}/{len(entries)}",
            ratio(len(done), len(entries)),
            timeouts,
            round(median(done), 1) if done else "-",
            count,
            yes,
            no,
            len(claims) - yes - no,
            ratio(yes, yes + no),
            ratio(no, yes + no),
            solo,
            round(solo / count, 3) if count else "-",
            sum(row[2] in ("P0", "P1") for row in accepted),
            sum(row[2] == "?" for row in accepted),
            price,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("recover")
    commands.add_parser("report")
    commands.add_parser("show").add_argument("id")
    commands.add_parser("metrics").add_argument("id")
    save = commands.add_parser("record")
    save.add_argument("id")
    save.add_argument("--source", default="current")
    save.add_argument("--replace", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
    with closing(sqlite3.connect(STATE / "history.sqlite3", timeout=5)) as db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS passes(id TEXT PRIMARY KEY, runs TEXT NOT NULL, decision TEXT)"
        )
        if args.command == "recover":
            recover(db)
        elif args.command == "report":
            report(db)
        else:
            record(db, args)


if __name__ == "__main__":
    main()
