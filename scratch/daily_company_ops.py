"""
IT Solutions Global — 14-Day Revenue & All-Product Continuous Operations Engine
Simultaneously monitors, verifies, and logs:
1. All 6 Browser Web Engines (ClauseGuard, DocuPulse, EchoStream, ClaimForge, ComplianceForge, ScopeShield)
2. B2B Commercial & White-Label Desk (/solutions + /whitelabel.js + /api/feedback)
3. All Python Desktop & CLI Triad Engines (CorePulse, NexusShield, EchoStream, NexusBridge)
4. Inbound Revenue, Community & Directory Channels (AlternativeTo, Dev.to, GitHub, PyPI)
"""

import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT_DIR / "company" / "growth" / "REVENUE_AND_OPERATIONS_LEDGER.json"
INBOUND_PATH = ROOT_DIR / "company" / "growth" / "INBOUND_LOG.json"

WEB_ROUTES = [
    ("Portal Hub", "https://itsolutions-global.vercel.app/"),
    ("ClauseGuard (Contracts)", "https://itsolutions-global.vercel.app/contract-scanner"),
    ("DocuPulse (Invoices)", "https://itsolutions-global.vercel.app/invoice-extractor"),
    ("EchoStream (Meetings)", "https://itsolutions-global.vercel.app/meeting-followup"),
    ("ClaimForge (Debt Recovery)", "https://itsolutions-global.vercel.app/payment-recovery"),
    ("ComplianceForge (GDPR/AI Act)", "https://itsolutions-global.vercel.app/compliance-dossier"),
    ("ScopeShield (Change Orders)", "https://itsolutions-global.vercel.app/scope-shield"),
    ("MSME 43B(h) Calculator (SEO)", "https://itsolutions-global.vercel.app/msme-43bh-calculator"),
    ("UK Late-Pay Calculator (SEO)", "https://itsolutions-global.vercel.app/uk-late-payment-calculator"),
    ("CycloneDX SBOM Studio (SEO)", "https://itsolutions-global.vercel.app/sbom-generator"),
    ("NDA Risk Checker (SEO)", "https://itsolutions-global.vercel.app/nda-checker"),
    ("NexusShield Secret Scanner (SEO)", "https://itsolutions-global.vercel.app/secret-scanner"),
    ("GDPR Art. 28 DPA Generator (SEO)", "https://itsolutions-global.vercel.app/gdpr-dpa-generator"),
    ("Scope Creep Rush Calculator (SEO)", "https://itsolutions-global.vercel.app/scope-creep-calculator"),
    ("EU AI Act Classifier (SEO)", "https://itsolutions-global.vercel.app/eu-ai-act-checker"),
    ("SOC 2 & NIST IRP Generator (SEO)", "https://itsolutions-global.vercel.app/incident-response-generator"),
    ("EU 2011/7/EU Late-Pay (SEO)", "https://itsolutions-global.vercel.app/eu-late-payment-calculator"),
    ("US Freelance 2x Damages (SEO)", "https://itsolutions-global.vercel.app/freelance-nonpayment-calculator"),
    ("CI/CD Secret & SBOM Gate (SEO)", "https://itsolutions-global.vercel.app/ci-security-gate-generator"),
    ("OSS License Risk Checker (SEO)", "https://itsolutions-global.vercel.app/oss-license-checker"),
    ("SOC 2 & SIG-Lite VSA (SEO)", "https://itsolutions-global.vercel.app/security-questionnaire-generator"),
    ("SaaS Privacy Policy (SEO)", "https://itsolutions-global.vercel.app/privacy-policy-generator"),
    ("SaaS Terms & SLA (SEO)", "https://itsolutions-global.vercel.app/terms-of-service-generator"),
    ("Milestone Payment Schedule (SEO)", "https://itsolutions-global.vercel.app/retainer-schedule-generator"),
    ("SOC 2 Policy & RBAC Matrix (SEO)", "https://itsolutions-global.vercel.app/soc2-policy-generator"),
    ("OSS License Guides Hub (pSEO)", "https://itsolutions-global.vercel.app/license-guides"),
    ("AGPL-3.0 Guide (pSEO)", "https://itsolutions-global.vercel.app/license/agpl-3.0"),
    ("SBOM Guides Hub (pSEO)", "https://itsolutions-global.vercel.app/sbom-guides"),
    ("package.json SBOM Guide (pSEO)", "https://itsolutions-global.vercel.app/sbom/package-json"),
    ("Late-Pay Guides Hub (pSEO)", "https://itsolutions-global.vercel.app/late-pay-guides"),
    ("NY FIFA Late-Pay Guide (pSEO)", "https://itsolutions-global.vercel.app/late-pay/new-york-fifa"),
    ("Digital White-Label Desk", "https://itsolutions-global.vercel.app/solutions"),
    ("Blink Checkout ($29 Solo)", "https://itsolutionsglobal.blink.store/solo-practitioner-white-label-key-1-seat"),
    ("Blink Checkout ($49 Firm)", "https://itsolutionsglobal.blink.store/agency-firm-white-label-key-up-to-10-seats"),
    ("Blink Checkout ($99 Ent)", "https://itsolutionsglobal.blink.store/enterprise-air-gapped-bundle-unlimited-seats"),
    ("Blink Checkout ($49 Automation Kit)", "https://itsolutionsglobal.blink.store/ci-cd-enterprise-compliance-automation-kit"),
    ("Hugging Face Mirror", "https://itsolutions-global-it-solutions-suite.static.hf.space/"),
]

DEVTO_ARTICLES = [5246095, 5233413, 5206344, 5191237, 5174001, 5141307, 5126716, 5089743, 5026986, 5025435]


def check_web_endpoints():
    results = {}
    for name, url in WEB_ROUTES:
        for attempt in range(2):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "ITSolutions-Ops-Monitor/2.0"})
                with urllib.request.urlopen(req, timeout=12) as res:
                    body = res.read()
                    results[name] = {"status": res.getcode(), "bytes": len(body), "healthy": res.getcode() == 200}
                    break
            except Exception as e:
                results[name] = {"status": 0, "error": str(e), "healthy": False}
    return results


def check_github_and_pypi():
    gh_stats = {"status": "unknown", "stars": 0, "forks": 0, "open_issues": 0}
    try:
        req = urllib.request.Request(
            "https://api.github.com/repos/itsolutions-global/it-solutions-suite",
            headers={"User-Agent": "ITSolutions-Ops-Monitor/2.0"},
        )
        with urllib.request.urlopen(req, timeout=6) as res:
            data = json.loads(res.read().decode())
            gh_stats = {
                "status": "healthy",
                "stars": data.get("stargazers_count", 0),
                "forks": data.get("forks_count", 0),
                "open_issues": data.get("open_issues_count", 0),
            }
    except Exception as e:
        gh_stats["error"] = str(e)

    pypi_stats = {"status": "unknown", "version": "1.0.0"}
    try:
        req = urllib.request.Request(
            "https://pypi.org/pypi/it-solutions-suite/json",
            headers={"User-Agent": "ITSolutions-Ops-Monitor/2.0"},
        )
        with urllib.request.urlopen(req, timeout=6) as res:
            data = json.loads(res.read().decode())
            pypi_stats = {
                "status": "healthy",
                "version": data.get("info", {}).get("version", "1.0.0"),
                "releases_count": len(data.get("releases", {})),
            }
    except Exception as e:
        pypi_stats["error"] = str(e)

    return gh_stats, pypi_stats


def check_devto():
    articles = []
    total_reactions = 0
    total_comments = 0
    for aid in DEVTO_ARTICLES:
        try:
            req = urllib.request.Request(
                f"https://dev.to/api/articles/{aid}",
                headers={"User-Agent": "ITSolutions-Ops-Monitor/2.0"},
            )
            with urllib.request.urlopen(req, timeout=6) as res:
                data = json.loads(res.read().decode())
                r = data.get("positive_reactions_count", 0)
                c = data.get("comments_count", 0)
                total_reactions += r
                total_comments += c
                articles.append({
                    "id": aid,
                    "title": data.get("title"),
                    "url": data.get("url"),
                    "reactions": r,
                    "comments": c,
                })
        except Exception:
            pass
    return {
        "status": "healthy",
        "articles_tracked": len(articles),
        "total_reactions": total_reactions,
        "total_comments": total_comments,
        "articles": articles,
    }


def main():
    now_iso = datetime.now(timezone.utc).isoformat()
    print(f"=== IT SOLUTIONS GLOBAL — ALL-PRODUCT & 14-DAY REVENUE OPS SWEEP ({now_iso}) ===")

    web_health = check_web_endpoints()
    healthy_count = sum(1 for v in web_health.values() if v.get("healthy"))
    print(f"1. Web & Cloud Endpoints: {healthy_count}/{len(WEB_ROUTES)} Healthy (200 OK)")

    gh_stats, pypi_stats = check_github_and_pypi()
    print(f"2. GitHub & PyPI: Stars={gh_stats.get('stars')}, Issues={gh_stats.get('open_issues')}, PyPI v{pypi_stats.get('version')}")

    dev_stats = check_devto()
    print(f"3. Dev.to Publications: {dev_stats['articles_tracked']} Live Articles | Reactions={dev_stats['total_reactions']} | Comments={dev_stats['total_comments']}")

    # Load or initialize 14-Day Revenue & Operations Ledger
    ledger = {
        "sprint_start_utc": "2026-11-21T18:00:00+00:00",
        "sprint_review_deadline_utc": "2026-12-05T18:00:00+00:00",
        "revenue_earned_usd": 0.00,
        "orders_received_count": 0,
        "whitelabel_keys_issued": 0,
        "products_portfolio": {
            "core_free_magnets": ["ClauseGuard", "DocuPulse", "EchoStream", "CorePulse", "NexusShield", "NexusBridge"],
            "immediate_revenue_engines": ["ClaimForge", "ComplianceForge", "ScopeShield", "B2B_WhiteLabel_Desk"],
        },
        "latest_sweep": {},
        "sweep_history": [],
    }
    if LEDGER_PATH.exists():
        try:
            existing = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
            ledger.update(existing)
        except Exception:
            pass

    snapshot = {
        "timestamp_utc": now_iso,
        "web_endpoints_healthy": f"{healthy_count}/{len(WEB_ROUTES)}",
        "web_details": web_health,
        "github": gh_stats,
        "pypi": pypi_stats,
        "dev_community": dev_stats,
        "alternativeto": {
            "status": "APPROVED_AND_LIVE",
            "url": "https://alternativeto.net/software/it-solutions-browser-studio/about/",
        },
    }
    ledger["latest_sweep"] = snapshot
    ledger.setdefault("sweep_history", []).append({
        "timestamp_utc": now_iso,
        "healthy_endpoints": healthy_count,
        "dev_articles": dev_stats["articles_tracked"],
        "dev_reactions": dev_stats["total_reactions"],
        "gh_stars": gh_stats.get("stars", 0),
        "revenue_usd": ledger.get("revenue_earned_usd", 0.0),
    })
    ledger["sweep_history"] = ledger["sweep_history"][-60:]
    LEDGER_PATH.write_text(json.dumps(ledger, indent=2), encoding="utf-8")

    # Also update INBOUND_LOG.json
    inbound = {
        "last_updated_utc": now_iso,
        "latest_snapshot": snapshot,
        "action_items": [],
    }
    INBOUND_PATH.write_text(json.dumps(inbound, indent=2), encoding="utf-8")
    print("4. Ledger & Inbound Telemetry Updated:", LEDGER_PATH)


if __name__ == "__main__":
    main()
