import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DIST_DIR = ROOT_DIR / "dist"
ZIP_PATH = DIST_DIR / "itsg-cicd-compliance-kit.zip"

FILES = {
    "README_QUICKSTART.md": """# IT Solutions Global — CI/CD + Enterprise Compliance Automation Kit

Thank you for purchasing the **CI/CD + Enterprise Compliance Automation Kit**!

## What Is Included
1. `.github/workflows/nexusshield-gate.yml` — Zero-dependency GitHub Actions gate running:
   - NexusShield SAST & Shannon-entropy secret scan
   - Git commit history secret audit (`scan-history`)
   - CycloneDX v1.5 SBOM generation (`sbom.cdx.json`)
   - Open-source copyleft license compatibility check (`AGPL-3.0`, `SSPL-1.0`, `GPL`)
2. `.pre-commit-config.yaml` — Local Git pre-commit hook blocking leaked keys before push.
3. `templates/GDPR_ART28_DPA_TEMPLATE.md` — GDPR Article 28 DPA with Annex I–III & EU SCCs.
4. `templates/SOC2_SIG_LITE_VSA_TEMPLATE.csv` — Truthful SOC 2 / SIG-Lite security questionnaire sheet.
5. `templates/SOW_MILESTONE_PAYMENT_SCHEDULE.md` — 50/25/25 deposit, work-pause, and conditional IP schedule.

## 60-Second Setup
1. Copy `.github/workflows/nexusshield-gate.yml` and `.pre-commit-config.yaml` into your repo root.
2. Push to GitHub — Actions automatically installs `it-solutions-suite` (pure Python stdlib, 0 external deps).
3. Support & commercial inquiries: `isgc@sedain.com` • https://itsolutions-global.vercel.app
""",
    ".github/workflows/nexusshield-gate.yml": """name: NexusShield Security, SBOM & License Gate

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  nexusshield-audit:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 30

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install IT Solutions Suite (Zero External Deps)
        run: pip install it-solutions-suite

      - name: Run NexusShield SAST & Secret Scan
        run: it-solutions shield scan . --fail-under 85 --output nexusshield-report.json

      - name: Audit Recent Git Commit History
        run: it-solutions shield scan-history . --commits 25 --output git-history-audit.json

      - name: Generate CycloneDX v1.5 SBOM
        if: always()
        run: it-solutions shield sbom . --output sbom.cdx.json

      - name: Audit OSS Licenses for Proprietary SaaS Copyleft Blockers
        if: always()
        run: it-solutions shield licenses sbom.cdx.json --model PROPRIETARY --output license-audit.json

      - name: Upload Security & Compliance Artifacts
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: nexusshield-compliance-bundle
          path: |
            sbom.cdx.json
            license-audit.json
            nexusshield-report.json
            git-history-audit.json
""",
    ".pre-commit-config.yaml": """repos:
  - repo: local
    hooks:
      - id: nexusshield-secret-gate
        name: NexusShield Secret & SAST Gate
        entry: it-solutions shield scan . --fail-under 90
        language: system
        pass_filenames: false
      - id: nexusshield-sbom
        name: NexusShield CycloneDX SBOM Export
        entry: it-solutions shield sbom . --output sbom.cdx.json
        language: system
        pass_filenames: false
""",
    "templates/GDPR_ART28_DPA_TEMPLATE.md": """# GDPR Article 28 Data Processing Addendum (Template)

- **Processor:** [YOUR COMPANY NAME]
- **Controller:** [CUSTOMER LEGAL NAME]
- **Governing Clauses:** EU Standard Contractual Clauses (Decision 2021/914) + UK IDTA.

## Annex II — Technical & Organizational Measures (Verify Before Signing)
- [ ] Encryption in transit (TLS 1.2+/1.3) and at rest (AES-256)
- [ ] Mandatory Multi-Factor Authentication (MFA) & Least-Privilege RBAC
- [ ] Strict prohibition on training AI/ML models with Controller Personal Data
- [ ] Encrypted automated backups & documented recovery testing
- [ ] Continuous SAST secret scanning & CycloneDX v1.5 SBOM governance

*Note: Template for operational convenience; review with qualified counsel before execution.*
""",
    "templates/SOC2_SIG_LITE_VSA_TEMPLATE.csv": """Domain,Question,Status,Response
Encryption,"Is all data encrypted in transit (TLS 1.2+/1.3) and at rest (AES-256)?",IMPLEMENTED,"Enforced across load balancers, databases, and object storage."
Access Control,"Is MFA mandatory for production and administrative access?",IMPLEMENTED,"Hardware key / TOTP enforced with least-privilege RBAC."
Incident Response,"Is a formal IRP maintained with <=72h breach notice?",IMPLEMENTED,"Aligned with NIST SP 800-61 and GDPR Article 33."
Supply Chain,"Are dependencies scanned with a CycloneDX v1.5 SBOM?",IMPLEMENTED,"Automated via it-solutions shield sbom & licenses in CI/CD."
AI Governance,"Is customer data excluded from third-party AI training?",IMPLEMENTED,"Zero model training on customer payloads."
""",
    "templates/SOW_MILESTONE_PAYMENT_SCHEDULE.md": """# SOW Milestone Payment Schedule (50 / 25 / 25)

1. **Milestone 1 — Kickoff Deposit (50%):** Due prior to project start.
2. **Milestone 2 — Midpoint / Staging Sign-Off (25%):** Due Net 7 upon staging delivery.
3. **Milestone 3 — Final Handover & IP Release (25%):** Due Net 7 upon final delivery.

- **Work Pause Right:** Provider may pause active work if any undisputed invoice is >7 days past due.
- **Conditional IP Transfer:** Ownership transfers strictly upon receipt of full and final payment.
""",
}


def main() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel_path, content in FILES.items():
            zf.writestr(rel_path, content)
    print(f"Built {ZIP_PATH} ({ZIP_PATH.stat().st_size} bytes, {len(FILES)} files)")


if __name__ == "__main__":
    main()
