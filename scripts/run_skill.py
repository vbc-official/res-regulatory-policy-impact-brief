#!/usr/bin/env python3
"""Python runner and input validator for res-regulatory-policy-impact-brief."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "468",
  "slug": "res-regulatory-policy-impact-brief",
  "title": "Analyzing New Laws and Regulatory Proposals for Operational Impact",
  "description": "Translates complex legislative texts, regulatory proposals, and compliance guidance into clear operational requirements, affected workflows, timeline milestones, and risk briefs (not legal advice).",
  "category": "Research, Learning & Critical Thinking",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Regulation or Policy Text",
      "detail": "Name, jurisdiction, version/status (draft vs. enacted), and relevant text or official summary."
    },
    {
      "field": "Organization & Product Profile",
      "detail": "Business model, user geographies, data types processed, and company size/revenue."
    },
    {
      "field": "Target Audience",
      "detail": "Leadership, product/engineering, legal/compliance prep, or customer-facing teams."
    },
    {
      "field": "Timeline Horizon",
      "detail": "Current date relative to effective dates, grace periods, and phased enforcement milestones."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Verify Applicability and Thresholds",
      "actions": [
        "Check territorial scope, entity classifications (controller/processor, provider/deployer), and size/revenue exemptions.",
        "Determine which product lines, geographies, or workflows are in-scope versus out-of-scope."
      ]
    },
    {
      "stepTitle": "Extract Core Obligations and Prohibitions",
      "actions": [
        "Catalog mandatory duties (disclosures, consent, audits, reporting, technical safeguards) and banned practices.",
        "Cite exact article/section numbers for every extracted requirement."
      ]
    },
    {
      "stepTitle": "Map Operational and Technical Gaps",
      "actions": [
        "Compare each obligation against current product architecture, data flows, contracts, and SOPs.",
        "Classify gaps by severity: Blocking/High Penalty, Moderate Process Change, or Minor Documentation."
      ]
    },
    {
      "stepTitle": "Build Phased Compliance Timeline",
      "actions": [
        "Sequence enforcement dates, grace periods, and internal engineering lead times.",
        "Identify no-regret foundational controls that satisfy multiple jurisdictions simultaneously."
      ]
    },
    {
      "stepTitle": "Package Executive Impact Brief",
      "actions": [
        "Summarize business impact, estimated effort, penalty exposure, and open ambiguities requiring outside legal counsel.",
        "Assign functional owners (Engineering, Product, Security, Legal) to each workstream."
      ]
    }
  ],
  "rules": [
    "Counsel Boundary Rule: Include an explicit notice that the brief is an operational analysis for planning and must be reviewed by qualified legal counsel before formal compliance sign-off.",
    "Citation Traceability: Every obligation row must reference the exact section/article of the source text.",
    "Draft-vs-Final Flag: Clearly mark requirements from proposed/draft bills as subject to amendment."
  ],
  "pitfalls": [
    "Reacting to sensationalized news headlines without checking applicability thresholds and exemptions.",
    "Treating a draft bill's early text as final enforceable law.",
    "Writing abstract legal summaries without mapping them to concrete engineering or operational owners."
  ],
  "checklist": [
    "Applicability & threshold determination summary.",
    "Article-cited obligation matrix mapped to internal systems and gap severity.",
    "Phased timeline with statutory deadlines and internal milestones.",
    "Executive risk brief flagging open legal ambiguities for counsel review."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
