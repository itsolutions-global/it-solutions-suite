import html
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PORTAL_DIR = ROOT_DIR / "company" / "growth" / "portal"
LICENSE_DIR = PORTAL_DIR / "license"
SITEMAP_PATH = PORTAL_DIR / "sitemap.xml"

OSS_LICENSE_RULES = {
    "AGPL-3.0": {"tier": "Network Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "COMPATIBLE", "note": "Requires source disclosure for SaaS/network users."},
    "AGPL-3.0-ONLY": {"tier": "Network Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "COMPATIBLE", "note": "Requires source disclosure for SaaS/network users."},
    "AGPL-3.0-OR-LATER": {"tier": "Network Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "COMPATIBLE", "note": "Requires source disclosure for SaaS/network users."},
    "SSPL-1.0": {"tier": "Network Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "BLOCKER", "note": "Server Side Public License triggers full-stack disclosure for SaaS."},
    "GPL-3.0": {"tier": "Strong Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "COMPATIBLE", "note": "Derivative/linked distribution requires GPL-3.0 source disclosure."},
    "GPL-3.0-ONLY": {"tier": "Strong Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "COMPATIBLE", "note": "Derivative/linked distribution requires GPL-3.0 source disclosure."},
    "GPL-3.0-OR-LATER": {"tier": "Strong Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "COMPATIBLE", "note": "Derivative/linked distribution requires GPL-3.0 source disclosure."},
    "GPL-2.0": {"tier": "Strong Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "REVIEW", "note": "GPL-2.0-only is incompatible with GPL-3.0; risky for proprietary linkage."},
    "GPL-2.0-ONLY": {"tier": "Strong Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "BLOCKER", "note": "Incompatible with both proprietary and GPL-3.0."},
    "EUPL-1.2": {"tier": "Strong Copyleft", "prop": "BLOCKER", "perm": "BLOCKER", "gpl3": "REVIEW", "note": "EU Public License includes network SaaS triggers."},
    "LGPL-2.1": {"tier": "Weak Copyleft", "prop": "REVIEW", "perm": "REVIEW", "gpl3": "COMPATIBLE", "note": "Safe if dynamically linked and user can relink; avoid static bundling."},
    "LGPL-3.0": {"tier": "Weak Copyleft", "prop": "REVIEW", "perm": "REVIEW", "gpl3": "COMPATIBLE", "note": "Requires relinking freedom or dynamic linking."},
    "MPL-2.0": {"tier": "Weak Copyleft", "prop": "REVIEW", "perm": "COMPATIBLE", "gpl3": "COMPATIBLE", "note": "File-level copyleft; modified MPL files must stay MPL-2.0."},
    "EPL-2.0": {"tier": "Weak Copyleft", "prop": "REVIEW", "perm": "REVIEW", "gpl3": "REVIEW", "note": "Module-level copyleft; check derivative packaging."},
    "MIT": {"tier": "Permissive", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Preserve copyright and MIT license notice."},
    "APACHE-2.0": {"tier": "Permissive + Patent", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Preserve NOTICE/license + patent retaliation clause."},
    "BSD-2-CLAUSE": {"tier": "Permissive", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Preserve copyright & disclaimer notice."},
    "BSD-3-CLAUSE": {"tier": "Permissive", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Preserve notice & no-endorsement clause."},
    "ISC": {"tier": "Permissive", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Preserve copyright & permission notice."},
    "UNLICENSE": {"tier": "Public Domain", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Public domain dedication."},
    "0BSD": {"tier": "Public Domain", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Zero-clause BSD; no attribution required."},
    "CC0-1.0": {"tier": "Public Domain", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Public domain waiver."},
    "PSF-2.0": {"tier": "Permissive", "prop": "PASS", "perm": "PASS", "gpl3": "PASS", "note": "Python Software Foundation permissive license."},
}


def badge_cls(verdict: str) -> str:
    if verdict in ("PASS", "COMPATIBLE"):
        return "b-ok"
    if verdict == "REVIEW":
        return "b-warn"
    return "b-bad"


def build_license_page(spdx: str, rule: dict, all_slugs: list[tuple[str, str]]) -> str:
    slug = spdx.lower()
    canonical = f"https://itsolutions-global.vercel.app/license/{slug}"
    faq_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": f"Can I Use {spdx} in Commercial SaaS? Copyleft Compatibility | NexusShield",
                "url": canonical,
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f"Can I use {spdx} in a proprietary Commercial SaaS product?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": f"Compatibility Verdict for Proprietary Commercial SaaS: {rule['prop']}. Category: {rule['tier']}. {rule['note']}",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": f"Is {spdx} compatible with permissive MIT or Apache-2.0 open source projects?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": f"Compatibility Verdict for Permissive OSS (MIT / Apache-2.0): {rule['perm']}. {rule['note']}",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": f"Can I combine {spdx} dependencies into a GPL-3.0 project?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": f"Compatibility Verdict for GPL-3.0 Projects: {rule['gpl3']}. {rule['note']}",
                        },
                    },
                ],
            },
        ],
    }

    sibling_links = "\n          ".join(
        f'<a href="/license/{html.escape(s_slug)}" class="btn-sm" style="text-decoration:none;">{html.escape(s_name)}</a>'
        for s_name, s_slug in all_slugs
        if s_slug != slug
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Can I Use {html.escape(spdx)} in Commercial SaaS? Copyleft Compatibility | NexusShield</title>
  <meta name="description" content="SPDX license compatibility guide for {html.escape(spdx)} ({html.escape(rule['tier'])}): Proprietary SaaS verdict ({html.escape(rule['prop'])}), MIT/Apache verdict ({html.escape(rule['perm'])}), GPL-3.0 verdict ({html.escape(rule['gpl3'])}).">
  <meta name="theme-color" content="#06080d">
  <link rel="canonical" href="{canonical}">
  <script type="application/ld+json">
{json.dumps(faq_ld, indent=2)}
  </script>
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="../feedback.css">
  <style>
    .visually-hidden:where(:not(:focus-within, :active)) {{
      position: absolute !important; clip-path: inset(50%) !important; overflow: hidden !important;
      width: 1px !important; height: 1px !important; margin: -1px !important; padding: 0 !important;
      border: 0 !important; white-space: nowrap !important;
    }}
    .skip-link:focus-visible {{
      position: fixed; top: 12px; left: 12px; z-index: 9999; background: #00f0ff; color: #06080d;
      padding: 10px 16px; border-radius: 8px; font-weight: 700; text-decoration: none;
    }}
    .lic-wrap {{ max-width: 980px; margin: 0 auto; padding: 36px 16px 60px; }}
    .lic-card {{ background: rgba(13,19,34,0.92); border: 1px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 24px; text-align: left; margin-top: 20px; }}
    table.lic-table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; text-align: left; margin-top: 12px; }}
    table.lic-table caption {{ padding: 8px 0; font-weight: 700; color: #cbd5e1; text-align: left; }}
    table.lic-table th, table.lic-table td {{ padding: 10px 12px; border-bottom: 1px solid rgba(255,255,255,0.1); }}
    table.lic-table th {{ color: #94a3b8; background: rgba(255,255,255,0.03); }}
    .badge {{ display: inline-block; padding: 3px 10px; border-radius: 99px; font-size: 0.78rem; font-weight: 700; }}
    .b-ok {{ background: rgba(16,185,129,0.18); color: #34d399; }}
    .b-warn {{ background: rgba(245,158,11,0.18); color: #fbbf24; }}
    .b-bad {{ background: rgba(239,68,68,0.2); color: #f87171; }}
    .btn-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }}
    .btn-sm {{ min-height: 40px; padding: 8px 12px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.2); background: rgba(255,255,255,0.05); color: #e2e8f0; font-size: 0.82rem; font-weight: 600; display: inline-flex; align-items: center; }}
  </style>
</head>
<body>
  <header>
    <a href="#main-content" class="skip-link visually-hidden">Skip to content</a>
    <div class="container nav-flex">
      <a href="/index.html" class="brand-link">
        <div class="brand-logo-symbol">IT</div>
        <div>
          <div class="brand-name">IT Solutions Global</div>
          <span class="brand-sub">NexusShield SPDX License Guide</span>
        </div>
      </a>
      <nav aria-label="Primary" class="nav-actions">
        <a href="/license-guides" class="btn-nav">&larr; All License Guides</a>
        <a href="/oss-license-checker" class="btn-nav">OSS License Checker</a>
        <a href="/sbom-generator" class="btn-nav">CycloneDX SBOM</a>
        <a href="/solutions" class="btn-nav" style="color:#34d399;border-color:rgba(16,185,129,0.45);font-weight:700;">💼 White-Label Keys</a>
      </nav>
    </div>
  </header>

  <main id="main-content" class="lic-wrap">
    <div style="text-align:center;">
      <span style="font-size:0.78rem;font-weight:700;padding:4px 12px;border-radius:99px;background:rgba(56,189,248,0.14);color:#38bdf8;border:1px solid rgba(56,189,248,0.35);">
        📜 SPDX Guide: {html.escape(spdx)} • Category: {html.escape(rule['tier'])}
      </span>
      <h1 tabindex="-1" style="font-size:2rem;margin:14px 0 10px;">Can I Use <span class="gradient-text">{html.escape(spdx)}</span> in Commercial SaaS?</h1>
      <p style="color:#94a3b8;max-width:740px;margin:0 auto;font-size:0.95rem;">{html.escape(rule['note'])}</p>
    </div>

    <section class="lic-card" aria-labelledby="matrixHeading">
      <h2 id="matrixHeading" style="font-size:1.15rem;margin:0 0 8px;">SPDX Compatibility Verdict by Distribution Model</h2>
      <table class="lic-table">
        <caption>Compatibility matrix for {html.escape(spdx)} dependencies</caption>
        <thead>
          <tr>
            <th scope="col">Target Distribution Model</th>
            <th scope="col">Compatibility Verdict</th>
            <th scope="col">Engineering Note</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Proprietary Commercial / Closed-Source SaaS</strong></td>
            <td><span class="badge {badge_cls(rule['prop'])}">{html.escape(rule['prop'])}</span></td>
            <td>{html.escape(rule['note'])}</td>
          </tr>
          <tr>
            <td><strong>Permissive Open Source (MIT / Apache-2.0)</strong></td>
            <td><span class="badge {badge_cls(rule['perm'])}">{html.escape(rule['perm'])}</span></td>
            <td>{html.escape(rule['note'])}</td>
          </tr>
          <tr>
            <td><strong>GPL-3.0 Open Source</strong></td>
            <td><span class="badge {badge_cls(rule['gpl3'])}">{html.escape(rule['gpl3'])}</span></td>
            <td>{html.escape(rule['note'])}</td>
          </tr>
        </tbody>
      </table>

      <div class="btn-row">
        <a href="/oss-license-checker" class="btn btn-primary" style="min-height:44px;display:inline-flex;align-items:center;text-decoration:none;">Audit Your SBOM Free &rarr;</a>
        <a href="/sbom-generator" class="btn-sm" style="text-decoration:none;">Generate CycloneDX v1.5 SBOM</a>
        <a href="/solutions" class="btn-sm" style="text-decoration:none;border-color:rgba(16,185,129,0.45);color:#34d399;">Unlock White-Label Key ($29)</a>
      </div>

      <p style="color:#64748b;font-size:0.78rem;margin:14px 0 0;">
        <strong>Non-Legal-Advice Notice:</strong> This automated SPDX compatibility matrix provides engineering triage only and does not constitute formal legal counsel.
      </p>
    </section>

    <section class="lic-card" aria-labelledby="siblingsHeading">
      <h2 id="siblingsHeading" style="font-size:1.05rem;margin:0 0 10px;">Compare Other SPDX Open-Source Licenses</h2>
      <div class="btn-row">
        {sibling_links}
      </div>
    </section>
  </main>

  <footer style="text-align:center;padding:24px 16px;color:#64748b;font-size:0.82rem;border-top:1px solid rgba(255,255,255,0.08);">
    <p style="margin:0;">IT Solutions Global • NexusShield Compliance &amp; SBOM Suite • <a href="/solutions" style="color:#38bdf8;">Commercial Licensing</a></p>
  </footer>
  <script src="../whitelabel.js"></script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "7deae0c9b78349ccb96e62cf3c56e747"}'></script>
</body>
</html>
"""


def build_hub_page(all_slugs: list[tuple[str, str]]) -> str:
    cards = []
    for spdx, slug in all_slugs:
        rule = OSS_LICENSE_RULES[spdx]
        cls = badge_cls(rule["prop"])
        cards.append(
            f'<a href="/license/{html.escape(slug)}" style="text-decoration:none;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:14px;display:block;">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">'
            f'<strong style="color:#f8fafc;font-size:0.95rem;">{html.escape(spdx)}</strong>'
            f'<span class="badge {cls}">SaaS: {html.escape(rule["prop"])}</span>'
            f'</div>'
            f'<div style="font-size:0.78rem;color:#94a3b8;margin-top:6px;">{html.escape(rule["tier"])} — {html.escape(rule["note"])}</div>'
            f'</a>'
        )
    cards_html = "\n        ".join(cards)
    index_json = json.dumps([slug for _, slug in all_slugs])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Open-Source SPDX License Compatibility Directory (AGPL, GPL, MIT, Apache) | NexusShield</title>
  <meta name="description" content="Quick-reference SPDX compatibility guides for 23 open-source licenses (AGPL-3.0, SSPL-1.0, GPL-3.0, LGPL, MPL-2.0, MIT, Apache-2.0) in Commercial SaaS, MIT, and GPL projects.">
  <meta name="theme-color" content="#06080d">
  <link rel="canonical" href="https://itsolutions-global.vercel.app/license-guides">
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="feedback.css">
  <style>
    .visually-hidden:where(:not(:focus-within, :active)) {{
      position: absolute !important; clip-path: inset(50%) !important; overflow: hidden !important;
      width: 1px !important; height: 1px !important; margin: -1px !important; padding: 0 !important;
      border: 0 !important; white-space: nowrap !important;
    }}
    .skip-link:focus-visible {{
      position: fixed; top: 12px; left: 12px; z-index: 9999; background: #00f0ff; color: #06080d;
      padding: 10px 16px; border-radius: 8px; font-weight: 700; text-decoration: none;
    }}
    .hub-wrap {{ max-width: 1120px; margin: 0 auto; padding: 36px 16px 60px; }}
    .hub-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px; margin-top: 24px; text-align: left; }}
    .badge {{ display: inline-block; padding: 2px 8px; border-radius: 99px; font-size: 0.72rem; font-weight: 700; }}
    .b-ok {{ background: rgba(16,185,129,0.18); color: #34d399; }}
    .b-warn {{ background: rgba(245,158,11,0.18); color: #fbbf24; }}
    .b-bad {{ background: rgba(239,68,68,0.2); color: #f87171; }}
  </style>
</head>
<body>
  <header>
    <a href="#main-content" class="skip-link visually-hidden">Skip to content</a>
    <div class="container nav-flex">
      <a href="index.html" class="brand-link">
        <div class="brand-logo-symbol">IT</div>
        <div>
          <div class="brand-name">IT Solutions Global</div>
          <span class="brand-sub">NexusShield SPDX Compatibility Directory</span>
        </div>
      </a>
      <nav aria-label="Primary" class="nav-actions">
        <a href="index.html" class="btn-nav">&larr; All Tools</a>
        <a href="oss-license-checker.html" class="btn-nav">OSS License Checker</a>
        <a href="sbom-generator.html" class="btn-nav">CycloneDX SBOM</a>
        <a href="solutions.html" class="btn-nav" style="color:#34d399;border-color:rgba(16,185,129,0.45);font-weight:700;">💼 White-Label Keys</a>
      </nav>
    </div>
  </header>

  <main id="main-content" class="hub-wrap">
    <div style="text-align:center;">
      <span style="font-size:0.78rem;font-weight:700;padding:4px 12px;border-radius:99px;background:rgba(56,189,248,0.14);color:#38bdf8;border:1px solid rgba(56,189,248,0.35);">
        📜 23 SPDX Open-Source License Compatibility Guides • Zero-Dependency Triage
      </span>
      <h1 tabindex="-1" style="font-size:2.05rem;margin:14px 0 10px;">Open-Source <span class="gradient-text">License Compatibility</span> Directory</h1>
      <p style="color:#94a3b8;max-width:740px;margin:0 auto;font-size:0.95rem;">
        Select any SPDX identifier below to check Commercial SaaS, MIT/Apache, and GPL-3.0 compatibility rules, or run a full CycloneDX SBOM scan in <a href="oss-license-checker.html" style="color:#00f0ff;">OSS License Checker</a>.
      </p>
    </div>

    <div class="hub-grid">
        {cards_html}
    </div>
  </main>

  <footer style="text-align:center;padding:24px 16px;color:#64748b;font-size:0.82rem;border-top:1px solid rgba(255,255,255,0.08);">
    <p style="margin:0;">IT Solutions Global • Non-Legal-Advice Engineering Triage • <a href="solutions.html" style="color:#38bdf8;">Commercial Licensing</a></p>
  </footer>
  <script src="whitelabel.js"></script>
  <script>
    const LICENSE_GUIDE_INDEX = {index_json};
  </script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "7deae0c9b78349ccb96e62cf3c56e747"}'></script>
</body>
</html>
"""


def update_sitemap(all_slugs: list[tuple[str, str]]) -> int:
    xml_text = SITEMAP_PATH.read_text(encoding="utf-8")
    urls_to_add = ["https://itsolutions-global.vercel.app/license-guides.html"] + [
        f"https://itsolutions-global.vercel.app/license/{slug}" for _, slug in all_slugs
    ]
    blocks = []
    for u in urls_to_add:
        if f"<loc>{u}</loc>" in xml_text:
            continue
        blocks.append(
            f"  <url>\n"
            f"    <loc>{u}</loc>\n"
            f"    <lastmod>2026-12-10</lastmod>\n"
            f"    <changefreq>daily</changefreq>\n"
            f"    <priority>0.9</priority>\n"
            f"  </url>"
        )
    if blocks:
        insert_blob = "\n".join(blocks) + "\n</urlset>"
        xml_text = xml_text.replace("</urlset>", insert_blob)
        SITEMAP_PATH.write_text(xml_text, encoding="utf-8")
    return len(blocks)


def main() -> None:
    LICENSE_DIR.mkdir(parents=True, exist_ok=True)
    all_slugs = [(spdx, spdx.lower()) for spdx in OSS_LICENSE_RULES.keys()]

    for spdx, slug in all_slugs:
        out_path = LICENSE_DIR / f"{slug}.html"
        out_path.write_text(build_license_page(spdx, OSS_LICENSE_RULES[spdx], all_slugs), encoding="utf-8")

    hub_path = PORTAL_DIR / "license-guides.html"
    hub_path.write_text(build_hub_page(all_slugs), encoding="utf-8")

    added = update_sitemap(all_slugs)
    print(f"Generated {len(all_slugs)} license pages + hub ({hub_path.name}). Added {added} sitemap URLs.")


if __name__ == "__main__":
    main()
