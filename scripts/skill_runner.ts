import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
