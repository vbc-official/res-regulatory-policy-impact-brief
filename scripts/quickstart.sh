#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="468"
SKILL_SLUG="res-regulatory-policy-impact-brief"
REPO_URL="https://github.com/vbc-official/res-regulatory-policy-impact-brief.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Regulation or Policy Text" "Name, jurisdiction, version/status (draft vs. enacted), and relevant text or official summary."
  printf '  - %s: %s\n' "Organization & Product Profile" "Business model, user geographies, data types processed, and company size/revenue."
  printf '  - %s: %s\n' "Target Audience" "Leadership, product/engineering, legal/compliance prep, or customer-facing teams."
  printf '  - %s: %s\n' "Timeline Horizon" "Current date relative to effective dates, grace periods, and phased enforcement milestones."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Applicability & threshold determination summary."
  printf '%s\n' "2. [ ] Article-cited obligation matrix mapped to internal systems and gap severity."
  printf '%s\n' "3. [ ] Phased timeline with statutory deadlines and internal milestones."
  printf '%s\n' "4. [ ] Executive risk brief flagging open legal ambiguities for counsel review."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
