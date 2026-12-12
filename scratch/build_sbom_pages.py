import html
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PORTAL_DIR = ROOT_DIR / "company" / "growth" / "portal"
SBOM_DIR = PORTAL_DIR / "sbom"
SITEMAP_PATH = PORTAL_DIR / "sitemap.xml"

SBOM_ECOSYSTEMS = [
    {
        "slug": "package-json",
        "manifest": "package.json",
        "ecosystem": "Node.js / npm",
        "purl": "pkg:npm/<name>@<version>",
        "sample": '{\n  "name": "saas-api",\n  "dependencies": {\n    "express": "^4.19.2",\n    "lodash": "4.17.21"\n  }\n}',
        "note": "Parses both dependencies and devDependencies into CycloneDX v1.5 JSON locally without running npm install.",
    },
    {
        "slug": "requirements-txt",
        "manifest": "requirements.txt",
        "ecosystem": "Python (pip)",
        "purl": "pkg:pypi/<name>@<version>",
        "sample": "fastapi==0.110.0\nuvicorn==0.29.0\nrequests>=2.31.0",
        "note": "Extracts pinned and ranged PyPI packages with offline CVE matching against known advisories.",
    },
    {
        "slug": "pyproject-toml",
        "manifest": "pyproject.toml",
        "ecosystem": "Python (PEP 621 / Poetry)",
        "purl": "pkg:pypi/<name>@<version>",
        "sample": '[project]\nname = "billing-service"\ndependencies = [\n  "pydantic>=2.6.0",\n  "httpx==0.27.0"\n]',
        "note": "Supports PEP 621 project.dependencies tables cleanly in pure Python stdlib and browser JS.",
    },
    {
        "slug": "go-mod",
        "manifest": "go.mod",
        "ecosystem": "Go Modules",
        "purl": "pkg:golang/<module>@<version>",
        "sample": "module github.com/acme/gateway\n\ngo 1.22\n\nrequire (\n\tgithub.com/gin-gonic/gin v1.9.1\n)",
        "note": "Generates standard pkg:golang PURLs from Go module require blocks for NTIA & EU CRA compliance.",
    },
    {
        "slug": "cargo-toml",
        "manifest": "Cargo.toml",
        "ecosystem": "Rust (Cargo)",
        "purl": "pkg:cargo/<crate>@<version>",
        "sample": '[package]\nname = "edge-worker"\nversion = "0.1.0"\n\n[dependencies]\nserde = "1.0.197"\ntokio = "1.36.0"',
        "note": "Extracts Rust crates (including inline table versions) into CycloneDX v1.5 components.",
    },
    {
        "slug": "pom-xml",
        "manifest": "pom.xml",
        "ecosystem": "Java (Maven)",
        "purl": "pkg:maven/<groupId>/<artifactId>@<version>",
        "sample": "<dependency>\n  <groupId>org.springframework.boot</groupId>\n  <artifactId>spring-boot-starter-web</artifactId>\n  <version>3.2.4</version>\n</dependency>",
        "note": "Documents Maven artifact coordinates alongside license audit guidance in procurement SBOM packs.",
    },
    {
        "slug": "gemfile",
        "manifest": "Gemfile",
        "ecosystem": "Ruby (Bundler)",
        "purl": "pkg:gem/<name>@<version>",
        "sample": 'source "https://rubygems.org"\ngem "rails", "~> 7.1.3"\ngem "pg", "~> 1.5"',
        "note": "Helps Rails teams map gem dependencies and pair them with AGPL/GPL copyleft checks before M&A or enterprise review.",
    },
]


def build_sbom_page(eco: dict) -> str:
    slug = eco["slug"]
    canonical = f"https://itsolutions-global.vercel.app/sbom/{slug}"
    faq_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": f"Generate CycloneDX v1.5 SBOM from {eco['manifest']} ({eco['ecosystem']}) | NexusShield",
                "url": canonical,
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f"How do I generate a CycloneDX v1.5 SBOM from {eco['manifest']} without uploading code?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": f"Paste your {eco['manifest']} into our client-side SBOM Studio (/sbom-generator) or run `pip install it-solutions-suite && it-solutions shield sbom . --output sbom.cdx.json`. {eco['note']}",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": f"What Package URL (PURL) format is generated for {eco['ecosystem']}?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": f"Components are emitted using the CycloneDX v1.5 standard PURL format `{eco['purl']}`.",
                        },
                    },
                ],
            },
        ],
    }

    siblings = "\n        ".join(
        f'<a href="/sbom/{html.escape(other["slug"])}" class="btn-sm" style="text-decoration:none;">{html.escape(other["manifest"])} ({html.escape(other["ecosystem"])})</a>'
        for other in SBOM_ECOSYSTEMS
        if other["slug"] != slug
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Generate CycloneDX v1.5 SBOM from {html.escape(eco['manifest'])} ({html.escape(eco['ecosystem'])}) | NexusShield</title>
  <meta name="description" content="Convert {html.escape(eco['manifest'])} ({html.escape(eco['ecosystem'])}) into a CycloneDX v1.5 JSON SBOM with PURLs ({html.escape(eco['purl'])}) 100% locally in your browser or pure Python CLI.">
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
    .sb-wrap {{ max-width: 980px; margin: 0 auto; padding: 36px 16px 60px; }}
    .sb-card {{ background: rgba(13,19,34,0.92); border: 1px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 24px; text-align: left; margin-top: 20px; }}
    pre.sb-code {{ background: #050811; border: 1px solid rgba(255,255,255,0.14); border-radius: 10px; padding: 14px; overflow-x: auto; font-family: monospace; font-size: 0.84rem; color: #e2e8f0; }}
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
          <span class="brand-sub">NexusShield CycloneDX v1.5 Guide</span>
        </div>
      </a>
      <nav aria-label="Primary" class="nav-actions">
        <a href="/sbom-guides" class="btn-nav">&larr; All SBOM Guides</a>
        <a href="/sbom-generator" class="btn-nav">SBOM Studio</a>
        <a href="/oss-license-checker" class="btn-nav">OSS License Checker</a>
        <a href="/solutions" class="btn-nav" style="color:#34d399;border-color:rgba(16,185,129,0.45);font-weight:700;">💼 White-Label Keys</a>
      </nav>
    </div>
  </header>

  <main id="main-content" class="sb-wrap">
    <div style="text-align:center;">
      <span style="font-size:0.78rem;font-weight:700;padding:4px 12px;border-radius:99px;background:rgba(56,189,248,0.14);color:#38bdf8;border:1px solid rgba(56,189,248,0.35);">
        📦 {html.escape(eco['ecosystem'])} • PURL: {html.escape(eco['purl'])}
      </span>
      <h1 tabindex="-1" style="font-size:2rem;margin:14px 0 10px;">Generate CycloneDX v1.5 SBOM from <span class="gradient-text">{html.escape(eco['manifest'])}</span></h1>
      <p style="color:#94a3b8;max-width:740px;margin:0 auto;font-size:0.95rem;">{html.escape(eco['note'])}</p>
    </div>

    <section class="sb-card" aria-labelledby="sampleHeading">
      <h2 id="sampleHeading" style="font-size:1.15rem;margin:0 0 8px;">1. Example {html.escape(eco['manifest'])} Input</h2>
      <pre class="sb-code">{html.escape(eco['sample'])}</pre>

      <h2 style="font-size:1.15rem;margin:18px 0 8px;">2. Zero-Dependency CLI Command (Pure Python Stdlib)</h2>
      <pre class="sb-code">pip install it-solutions-suite
it-solutions shield sbom . --output sbom.cdx.json
it-solutions shield licenses sbom.cdx.json --model PROPRIETARY</pre>

      <div class="btn-row">
        <a href="/sbom-generator" class="btn btn-primary" style="min-height:44px;display:inline-flex;align-items:center;text-decoration:none;">Open Free Browser SBOM Studio &rarr;</a>
        <a href="/oss-license-checker" class="btn-sm" style="text-decoration:none;">Check Copyleft License Risk</a>
        <a href="/ci-security-gate-generator" class="btn-sm" style="text-decoration:none;">Generate GitHub Actions Gate</a>
        <a href="/solutions" class="btn-sm" style="text-decoration:none;border-color:rgba(16,185,129,0.45);color:#34d399;">White-Label Keys ($29)</a>
      </div>
    </section>

    <section class="sb-card" aria-labelledby="otherEcoHeading">
      <h2 id="otherEcoHeading" style="font-size:1.05rem;margin:0 0 10px;">Other Package Manifests &amp; Ecosystems</h2>
      <div class="btn-row">
        {siblings}
      </div>
    </section>
  </main>

  <footer style="text-align:center;padding:24px 16px;color:#64748b;font-size:0.82rem;border-top:1px solid rgba(255,255,255,0.08);">
    <p style="margin:0;">IT Solutions Global • NexusShield Supply-Chain &amp; SBOM Suite • <a href="/solutions" style="color:#38bdf8;">Commercial Licensing</a></p>
  </footer>
  <script src="../whitelabel.js"></script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "7deae0c9b78349ccb96e62cf3c56e747"}'></script>
</body>
</html>
"""


def build_hub_page() -> str:
    cards = []
    for eco in SBOM_ECOSYSTEMS:
        cards.append(
            f'<a href="/sbom/{html.escape(eco["slug"])}" style="text-decoration:none;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:14px;display:block;">'
            f'<strong style="color:#f8fafc;font-size:0.95rem;">{html.escape(eco["manifest"])} ({html.escape(eco["ecosystem"])})</strong>'
            f'<div style="font-size:0.78rem;color:#94a3b8;margin-top:6px;">{html.escape(eco["note"])}</div>'
            f'</a>'
        )
    cards_html = "\n        ".join(cards)
    index_json = json.dumps([eco["slug"] for eco in SBOM_ECOSYSTEMS])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>CycloneDX v1.5 SBOM Manifest Guides (npm, Python, Go, Rust, Maven, Ruby) | NexusShield</title>
  <meta name="description" content="Ecosystem guides for generating CycloneDX v1.5 SBOMs from package.json, requirements.txt, pyproject.toml, go.mod, Cargo.toml, pom.xml, and Gemfile locally.">
  <meta name="theme-color" content="#06080d">
  <link rel="canonical" href="https://itsolutions-global.vercel.app/sbom-guides">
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
          <span class="brand-sub">NexusShield SBOM Ecosystem Guides</span>
        </div>
      </a>
      <nav aria-label="Primary" class="nav-actions">
        <a href="index.html" class="btn-nav">&larr; All Tools</a>
        <a href="sbom-generator.html" class="btn-nav">SBOM Studio</a>
        <a href="oss-license-checker.html" class="btn-nav">OSS License Checker</a>
        <a href="solutions.html" class="btn-nav" style="color:#34d399;border-color:rgba(16,185,129,0.45);font-weight:700;">💼 White-Label Keys</a>
      </nav>
    </div>
  </header>

  <main id="main-content" class="hub-wrap">
    <div style="text-align:center;">
      <span style="font-size:0.78rem;font-weight:700;padding:4px 12px;border-radius:99px;background:rgba(56,189,248,0.14);color:#38bdf8;border:1px solid rgba(56,189,248,0.35);">
        📦 7 Ecosystem Guides • CycloneDX v1.5 + Zero Server Uploads
      </span>
      <h1 tabindex="-1" style="font-size:2.05rem;margin:14px 0 10px;">CycloneDX v1.5 <span class="gradient-text">SBOM Ecosystem Guides</span></h1>
      <p style="color:#94a3b8;max-width:740px;margin:0 auto;font-size:0.95rem;">
        Choose your manifest format below or convert manifests immediately in the <a href="sbom-generator.html" style="color:#00f0ff;">CycloneDX SBOM Studio</a>.
      </p>
    </div>

    <div class="hub-grid">
        {cards_html}
    </div>
  </main>

  <footer style="text-align:center;padding:24px 16px;color:#64748b;font-size:0.82rem;border-top:1px solid rgba(255,255,255,0.08);">
    <p style="margin:0;">IT Solutions Global • Local-First DevSecOps Suite • <a href="solutions.html" style="color:#38bdf8;">Commercial Licensing</a></p>
  </footer>
  <script src="whitelabel.js"></script>
  <script>
    const SBOM_GUIDE_INDEX = {index_json};
  </script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "7deae0c9b78349ccb96e62cf3c56e747"}'></script>
</body>
</html>
"""


def update_sitemap() -> int:
    xml_text = SITEMAP_PATH.read_text(encoding="utf-8")
    urls_to_add = ["https://itsolutions-global.vercel.app/sbom-guides.html"] + [
        f"https://itsolutions-global.vercel.app/sbom/{eco['slug']}" for eco in SBOM_ECOSYSTEMS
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
        xml_text = xml_text.replace("</urlset>", "\n".join(blocks) + "\n</urlset>")
        SITEMAP_PATH.write_text(xml_text, encoding="utf-8")
    return len(blocks)


def main() -> None:
    SBOM_DIR.mkdir(parents=True, exist_ok=True)
    for eco in SBOM_ECOSYSTEMS:
        (SBOM_DIR / f"{eco['slug']}.html").write_text(build_sbom_page(eco), encoding="utf-8")
    (PORTAL_DIR / "sbom-guides.html").write_text(build_hub_page(), encoding="utf-8")
    added = update_sitemap()
    print(f"Generated {len(SBOM_ECOSYSTEMS)} SBOM ecosystem pages + hub (sbom-guides.html). Added {added} sitemap URLs.")


if __name__ == "__main__":
    main()
