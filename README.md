# Analyzing New Laws and Regulatory Proposals for Operational Impact (Phân tích tác động vận hành từ dự thảo luật và chính sách quản lý mới)

> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-regulatory-policy-impact-brief` | **License:** MIT

- **EN:** Translates complex legislative texts, regulatory proposals, and compliance guidance into clear operational requirements, affected workflows, timeline milestones, and risk briefs (not legal advice).
- **VI:** **Phân tích tác động vận hành từ dự thảo luật và chính sách quản lý mới** - Chuyển dịch văn bản lập pháp, dự thảo quy định và hướng dẫn tuân thủ phức tạp thành yêu cầu vận hành rõ ràng, quy trình bị ảnh hưởng, mốc thời gian và bản tin rủi ro.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Analyzing New Laws and Regulatory Proposals for Operational Impact** (**Phân tích tác động vận hành từ dự thảo luật và chính sách quản lý mới**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Assessing how a newly passed law or draft regulation (e.g., AI Act, privacy law, financial/health rule) impacts product or operations.
- Preparing executive briefings and cross-functional compliance roadmaps ahead of enforcement deadlines.
- Comparing regulatory requirements across multiple jurisdictions to design a unified product baseline.

**Sample Prompts (EN / VI):**
- *"Use `res-regulatory-policy-impact-brief` to execute Analyzing New Laws and Regulatory Proposals for Operational Impact for my current project."*
- *"Áp dụng skill `res-regulatory-policy-impact-brief` (Phân tích tác động vận hành từ dự thảo luật và chính sách quản lý mới) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Analyzing New Laws and Regulatory Proposals for Operational Impact."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Primary Text Fidelity: Base analysis on the actual statutory/regulatory text and official agency guidance, not media summaries.
- Scope Before Obligations: First determine whether the entity, product, or data falls inside jurisdictional and threshold triggers.
- Operational Translation: Convert legal obligations into concrete engineering, process, documentation, and vendor controls.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Regulation or Policy Text** | Name, jurisdiction, version/status (draft vs. enacted), and relevant text or official summary. |
| **Organization & Product Profile** | Business model, user geographies, data types processed, and company size/revenue. |
| **Target Audience** | Leadership, product/engineering, legal/compliance prep, or customer-facing teams. |
| **Timeline Horizon** | Current date relative to effective dates, grace periods, and phased enforcement milestones. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Regulation or Policy Text": "<Name, jurisdiction, version/status (draft vs. en>",
  "Organization & Product Profile": "<Business model, user geographies, data types pro>",
  "Target Audience": "<Leadership, product/engineering, legal/complianc>",
  "Timeline Horizon": "<Current date relative to effective dates, grace >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Verify Applicability and Thresholds
  - Check territorial scope, entity classifications (controller/processor, provider/deployer), and size/revenue exemptions.
  - Determine which product lines, geographies, or workflows are in-scope versus out-of-scope.

### Step 2: Extract Core Obligations and Prohibitions
  - Catalog mandatory duties (disclosures, consent, audits, reporting, technical safeguards) and banned practices.
  - Cite exact article/section numbers for every extracted requirement.

### Step 3: Map Operational and Technical Gaps
  - Compare each obligation against current product architecture, data flows, contracts, and SOPs.
  - Classify gaps by severity: Blocking/High Penalty, Moderate Process Change, or Minor Documentation.

### Step 4: Build Phased Compliance Timeline
  - Sequence enforcement dates, grace periods, and internal engineering lead times.
  - Identify no-regret foundational controls that satisfy multiple jurisdictions simultaneously.

### Step 5: Package Executive Impact Brief
  - Summarize business impact, estimated effort, penalty exposure, and open ambiguities requiring outside legal counsel.
  - Assign functional owners (Engineering, Product, Security, Legal) to each workstream.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Counsel Boundary Rule: Include an explicit notice that the brief is an operational analysis for planning and must be reviewed by qualified legal counsel before formal compliance sign-off.
- Citation Traceability: Every obligation row must reference the exact section/article of the source text.
- Draft-vs-Final Flag: Clearly mark requirements from proposed/draft bills as subject to amendment.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Reacting to sensationalized news headlines without checking applicability thresholds and exemptions.
- [!] Treating a draft bill's early text as final enforceable law.
- [!] Writing abstract legal summaries without mapping them to concrete engineering or operational owners.

### Verification Checklist
- [ ] Applicability & threshold determination summary.
- [ ] Article-cited obligation matrix mapped to internal systems and gap severity.
- [ ] Phased timeline with statutory deadlines and internal milestones.
- [ ] Executive risk brief flagging open legal ambiguities for counsel review.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/res-regulatory-policy-impact-brief.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\res-regulatory-policy-impact-brief` (Windows) or `~/.gemini/config/plugins/res-regulatory-policy-impact-brief` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/res-regulatory-policy-impact-brief/` into `.agents/skills/res-regulatory-policy-impact-brief` or `.claude/skills/res-regulatory-policy-impact-brief`.

### Repository Layout / Cấu trúc tệp
```text
res-regulatory-policy-impact-brief/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/res-regulatory-policy-impact-brief/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
