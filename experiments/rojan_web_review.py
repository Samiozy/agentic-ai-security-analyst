"""Export the same evidence against baseline/current KB; leave judgments blank."""
import argparse
import json
import subprocess
from pathlib import Path
from unittest.mock import patch
from agent.retrieval import grounding
from knowledge_base.loader import read_sections

ROOT = Path(__file__).resolve().parents[1]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--baseline", default="bbb705a")
    p.add_argument("--findings", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    findings = json.loads(args.findings.read_text())
    baseline = []
    for name in ("cve_knowledge_base.md", "web_security_kb.md", "scanner_guidance.md", "service_security_kb.md"):
        text = subprocess.check_output(["git", "show", f"{args.baseline}:knowledge_base/{name}"], cwd=ROOT, text=True)
        for raw in text.split("\n# "):
            chunk = raw.strip().lstrip("#").strip()
            if chunk:
                baseline.append({"source": name, "title": chunk.splitlines()[0].strip(), "text": chunk})
    with patch("agent.retrieval.read_sections", return_value=baseline):
        before = grounding(findings)
    after = grounding(findings)
    rows = []
    for version, pairs in (("before", before), ("after", after)):
        for pair in pairs:
            for doc in pair["candidates"]:
                rows.append({"version": version, "finding": pair["finding"],
                             "candidate": doc, "verified_grounded": None})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"baseline": args.baseline, "rows": rows,
                                       "before": before, "after": after}, indent=2))
    print(f"Saved {len(rows)} candidate rows; manual review required: {args.output}")

if __name__ == "__main__":
    main()
