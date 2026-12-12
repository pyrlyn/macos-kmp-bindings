#!/usr/bin/env python3
"""Combine measured batch reports; never convert discovery into coverage."""
import argparse
import json
from pathlib import Path


def aggregate(folder):
    files = [folder / "pilot-results.json", *sorted(folder.glob("batch-*-results.json"))]
    rows = []
    seen = set()
    counts = {"reviewed_scopes": 0, "generated": 0, "reused_platform": 0, "representative_runtime_pass": 0, "generated_runtime_pass": 0, "reused_runtime_pass": 0, "runtime_blocked": 0, "declaration_only": 0}
    for file in files:
        for entry in json.loads(file.read_text())["frameworks"]:
            key = (entry["name"], entry.get("header"))
            if key in seen:
                raise ValueError(f"Repeated scope: {key}")
            seen.add(key)
            status = entry["macos_arm64"]
            binding = entry["binding"]
            if binding.startswith("platform."):
                kind = "reused_platform"
            elif binding.startswith("Natigen"):
                kind = "generated"
            else:
                raise ValueError(f"Unknown binding: {binding}")
            counts[kind] += 1
            counts["reviewed_scopes"] += 1
            if status.endswith("runtime-pass"):
                counts["representative_runtime_pass"] += 1
                counts["generated_runtime_pass" if kind == "generated" else "reused_runtime_pass"] += 1
            elif status.endswith("runtime-blocked"):
                counts["runtime_blocked"] += 1
            elif status.endswith("declaration-only"):
                counts["declaration_only"] += 1
            else:
                raise ValueError(f"Unclassified measured status: {status}")
            rows.append({"batch": file.name, **entry})
    return {"schema": 1, "scope": "Measured partial scopes only, not whole-framework or SDK coverage", "summary": counts, "scopes": rows}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, default=Path("inventory"))
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    output = args.inventory / "coverage.json"
    content = json.dumps(aggregate(args.inventory), indent=2, sort_keys=True) + "\n"
    if args.check:
        if output.read_text() != content:
            raise SystemExit("coverage.json is stale")
    else:
        output.write_text(content)
    print(json.loads(content)["summary"])


if __name__ == "__main__":
    main()
