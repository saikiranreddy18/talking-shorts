"""Store and retrieve editing feedback, reference lessons, and reusable recipes."""
import argparse
import json
import os
from pathlib import Path
import re
import sqlite3
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS edits (
    scope TEXT, project TEXT, revision TEXT, payload TEXT, recorded_at TEXT,
    PRIMARY KEY (scope, project, revision)
);
CREATE TABLE IF NOT EXISTS references_studied (
    scope TEXT, style TEXT, source TEXT, cue REAL, technique TEXT,
    PRIMARY KEY (scope, style, source, cue)
);
CREATE TABLE IF NOT EXISTS recipes (
    scope TEXT, recipe TEXT, payload TEXT,
    PRIMARY KEY (scope, recipe)
);
"""


def read_payload(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


def required_text(data, *keys):
    for key in keys:
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Provide a nonempty {key}")


def eligible_edits(conn, scope, technique):
    decisions = {}
    rows = conn.execute(
        "SELECT project,payload FROM edits WHERE scope=? ORDER BY recorded_at DESC", (scope,))
    for project, payload in rows:
        data = json.loads(payload)
        if technique in data["techniques"] and data["outcome"] in {"accepted", "rejected", "mixed"}:
            decisions.setdefault(project, data["outcome"])
    accepted = sorted(project for project, outcome in decisions.items() if outcome == "accepted")
    rejected = sorted(project for project, outcome in decisions.items() if outcome == "rejected")
    return accepted, rejected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "talking-shorts-data" / "memory.sqlite3"
    parser.add_argument("--db", type=Path, default=default)
    parser.add_argument("--scope", required=True, help="Stable creator or workspace key")
    modes = parser.add_subparsers(dest="mode", required=True)
    for mode in ("record-edit", "record-reference", "promote"):
        modes.add_parser(mode).add_argument("payload", type=Path)
    recall = modes.add_parser("recall")
    recall.add_argument("--style")
    recall.add_argument("--project")
    recall.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    if not re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}", args.scope):
        parser.error("Use a stable scope with letters, digits, dots, hyphens or underscores")
    args.db.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(args.db) as conn:
        conn.executescript(SCHEMA)
        if args.mode == "recall":
            if args.limit < 1:
                parser.error("Limit must be positive")
            where, params = "scope=?", [args.scope]
            if args.project:
                where += " AND project=?"
                params.append(args.project)
            if args.style:
                where += " AND json_extract(payload,'$.style')=?"
                params.append(args.style)
            history = [json.loads(row[0]) for row in conn.execute(
                "SELECT payload FROM edits WHERE " + where + " ORDER BY recorded_at DESC LIMIT ?",
                (*params, args.limit))]
            references = [dict(style=s, source=u, cue=t, technique=n) for s,u,t,n in conn.execute(
                "SELECT style,source,cue,technique FROM references_studied WHERE scope=? AND (? IS NULL OR style=?) ORDER BY rowid DESC LIMIT ?",
                (args.scope, args.style, args.style, args.limit))]
            recipes = [json.loads(row[0]) for row in conn.execute(
                "SELECT payload FROM recipes WHERE scope=? ORDER BY rowid DESC LIMIT ?", (args.scope,args.limit))]
            for recipe in recipes:
                accepted, rejected = eligible_edits(conn, args.scope, recipe["technique"])
                recipe["current_supported_projects"] = accepted
                recipe["current_rejected_projects"] = rejected
                recipe["needs_review"] = bool(rejected or len(accepted) < 2)
            print(json.dumps(dict(history=history,references=references,recipes=recipes),ensure_ascii=True,indent=2))
            return
        data = read_payload(args.payload)
        if args.mode == "record-edit":
            required_text(data,"project","revision","style","render_sha256","outcome","lesson")
            if not re.fullmatch("[0-9a-f]{64}",data["render_sha256"]):
                parser.error("Provide the SHA-256 of the reviewed render")
            if data["outcome"] not in {"self-reviewed","accepted","rejected","mixed"}:
                parser.error("Choose self-reviewed, accepted, rejected or mixed")
            if not isinstance(data.get("techniques"),list) or not data["techniques"] or any(
                    not isinstance(x,str) or not x.strip() for x in data["techniques"]):
                parser.error("Provide nonempty technique keys")
            if data["outcome"] != "self-reviewed":
                required_text(data,"feedback")
            conn.execute("INSERT INTO edits VALUES (?,?,?,?,?) ON CONFLICT(scope,project,revision) DO UPDATE SET payload=excluded.payload, recorded_at=excluded.recorded_at",
                         (args.scope,data["project"],data["revision"],json.dumps(data),datetime.now(timezone.utc).isoformat()))
        elif args.mode == "record-reference":
            required_text(data,"style","source","technique")
            cue = data.get("cue")
            if not isinstance(cue,(int,float)) or not 0 <= cue < float("inf"):
                parser.error("Provide an observed cue in seconds")
            conn.execute("INSERT INTO references_studied VALUES (?,?,?,?,?) ON CONFLICT(scope,style,source,cue) DO UPDATE SET technique=excluded.technique",
                         (args.scope,data["style"],data["source"],cue,data["technique"]))
        else:
            required_text(data,"recipe","technique","when","steps","check")
            accepted, rejected = eligible_edits(conn,args.scope,data["technique"])
            if len(accepted) < 2 or rejected:
                parser.error("A reusable recipe needs acceptance in two distinct projects and no unresolved rejection")
            data["supported_projects"] = accepted
            conn.execute("INSERT INTO recipes VALUES (?,?,?) ON CONFLICT(scope,recipe) DO UPDATE SET payload=excluded.payload",
                         (args.scope,data["recipe"],json.dumps(data)))
    print(f"Saved {args.mode} in scope {args.scope}")


if __name__ == "__main__":
    main()
