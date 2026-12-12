import html
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PORTAL_DIR = ROOT_DIR / "company" / "growth" / "portal"
LATEPAY_DIR = PORTAL_DIR / "late-pay"
SITEMAP_PATH = PORTAL_DIR / "sitemap.xml"

LATE_PAY_JURISDICTIONS = [
    {
        "slug": "new-york-fifa",
        "title": "New York Freelance Isn't Free Act (NY GBL § 1410) Double Damages Guide",
        "region": "New York, USA",
        "statute": "NY General Business Law Article 44-A (§ 1410 et seq.)",
        "deadline": "30 days (unless contract specifies earlier date)",
        "penalty": "Up to 2x Double Damages + Reasonable Attorney's Fees + Civil Penalties",
        "tool_url": "/freelance-nonpayment-calculator",
        "summary": "Under New York's statewide Freelance Isn't Free Act, hiring parties must pay independent contractors within 30 days of work completion and are liable for double damages if they withhold payment.",
    },
    {
        "slug": "california-sb988",
        "title": "California SB 988 Freelance Worker Protection Act Penalty & Demand Guide",
        "region": "California, USA",
        "statute": "California Business & Professions Code § 18100 (SB 988)",
        "deadline": "30 days after work completion if no contract date is specified",
        "penalty": "Up to 2x Twice the Unpaid Amount + Attorney's Fees & Injunctive Relief",
        "tool_url": "/freelance-nonpayment-calculator",
        "summary": "Effective January 1, 2025, California SB 988 mandates written contracts for freelance services ($250+) and exposes late-paying clients to double damages in civil court.",
    },
    {
        "slug": "illinois-fwpa",
        "title": "Illinois Freelance Worker Protection Act (820 ILCS 193) Penalty Guide",
        "region": "Illinois, USA",
        "statute": "Illinois Freelance Worker Protection Act (820 ILCS 193)",
        "deadline": "30 days after completion of contracted services",
        "penalty": "2x Double Damages + Statutory Interest + Attorney's Fees",
        "tool_url": "/freelance-nonpayment-calculator",
        "summary": "Illinois requires contracting entities to pay freelance workers ($500+ aggregate) within 30 days of service completion or face automatic double damages under 820 ILCS 193.",
    },
    {
        "slug": "india-msme-43bh",
        "title": "India MSME Section 16 Compound Interest & Income Tax Section 43B(h) Guide",
        "region": "India",
        "statute": "MSMED Act, 2006 (Sec. 15–16) & Income Tax Act Sec. 43B(h)",
        "deadline": "45 days maximum with written agreement (15 days without agreement)",
        "penalty": "3x RBI Bank Rate Compounded Monthly + Corporate Buyer Tax Disallowance",
        "tool_url": "/msme-43bh-calculator",
        "summary": "Delaying payment to registered Micro or Small Enterprises beyond 15/45 days triggers non-deductible expense disallowance under Section 43B(h) plus 3x RBI monthly compound interest.",
    },
    {
        "slug": "uk-late-payment-1998",
        "title": "UK Late Payment of Commercial Debts (Interest) Act 1998 Guide",
        "region": "United Kingdom",
        "statute": "Late Payment of Commercial Debts (Interest) Act 1998",
        "deadline": "30 days (default statutory credit period)",
        "penalty": "8% + Bank of England Base Rate Simple Interest + £40 / £70 / £100 Fixed Compensation",
        "tool_url": "/uk-late-payment-calculator",
        "summary": "UK freelancers and B2B suppliers have a statutory right to charge 8% above the Bank of England Base Rate plus fixed debt recovery compensation (£40–£100 per invoice).",
    },
    {
        "slug": "eu-directive-2011-7-eu",
        "title": "EU Late Payment Directive 2011/7/EU Interest & €40 Recovery Fee Guide",
        "region": "European Union",
        "statute": "Directive 2011/7/EU on Combating Late Payment in Commercial Transactions",
        "deadline": "30 calendar days B2B default (60 days max if expressly agreed)",
        "penalty": "ECB Reference Rate + 8% Statutory Interest + €40 Minimum Fixed Recovery Fee",
        "tool_url": "/eu-late-payment-calculator",
        "summary": "Across EU member states, overdue B2B invoices automatically accrue ECB base rate + 8% statutory interest and entitle suppliers to a €40 fixed recovery compensation per invoice.",
    },
    {
        "slug": "us-prompt-pay",
        "title": "US Freelance Contract Late Fee & Interest Demand Notice Guide",
        "region": "United States (Federal / Multi-State)",
        "statute": "Contractual Late Fee + State Commercial Interest Laws",
        "deadline": "Net 15 / Net 30 per signed Statement of Work (SOW)",
        "penalty": "Contractual 1.5%/mo Late Fee + Work-Pause & Conditional IP Retention",
        "tool_url": "/payment-recovery",
        "summary": "Even in states without a Freelance Isn't Free statute, pairing clear Net-15/30 terms with a work-pause notice and Conditional IP Reservation resolves most overdue agency invoices.",
    },
]


def build_page(j: dict) -> str:
    slug = j["slug"]
    canonical = f"https://itsolutions-global.vercel.app/late-pay/{slug}"
    faq_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "name": j["title"], "url": canonical},
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f"What is the statutory payment deadline under {j['statute']}?",
                        "acceptedAnswer": {"@type": "Answer", "text": f"Standard deadline in {j['region']}: {j['deadline']}. {j['summary']}"},
                    },
                    {
                        "@type": "Question",
                        "name": f"What penalties apply for late payment in {j['region']}?",
                        "acceptedAnswer": {"@type": "Answer", "text": f"Statutory/contractual remedies: {j['penalty']}."},
                    },
                ],
            },
        ],
    }

    siblings = "\n        ".join(
        f'<a href="/late-pay/{html.escape(other["slug"])}" class="btn-sm" style="text-decoration:none;">{html.escape(other["region"])}</a>'
        for other in LATE_PAY_JURISDICTIONS
        if other["slug"] != slug
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(j['title'])} | ClaimForge</title>
  <meta name="description" content="{html.escape(j['summary'])} Calculate statutory interest and draft a formal demand notice 100% locally.">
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
    .lp-wrap {{ max-width: 980px; margin: 0 auto; padding: 36px 16px 60px; }}
    .lp-card {{ background: rgba(13,19,34,0.92); border: 1px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 24px; text-align: left; margin-top: 20px; }}
    table.lp-table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; text-align: left; margin-top: 12px; }}
    table.lp-table caption {{ padding: 8px 0; font-weight: 700; color: #cbd5e1; text-align: left; }}
    table.lp-table th, table.lp-table td {{ padding: 10px 12px; border-bottom: 1px solid rgba(255,255,255,0.1); }}
    table.lp-table th {{ color: #94a3b8; background: rgba(255,255,255,0.03); width: 220px; }}
    .btn-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }}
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
          <span class="brand-sub">ClaimForge Statutory Recovery Guide</span>
        </div>
      </a>
      <nav aria-label="Primary" class="nav-actions">
        <a href="/late-pay-guides" class="btn-nav">&larr; All Late-Pay Guides</a>
        <a href="{html.escape(j['tool_url'])}" class="btn-nav">Open Calculator</a>
        <a href="/payment-recovery" class="btn-nav">ClaimForge</a>
        <a href="/solutions" class="btn-nav" style="color:#34d399;border-color:rgba(16,185,129,0.45);font-weight:700;">💼 White-Label Keys</a>
      </nav>
    </div>
  </header>

  <main id="main-content" class="lp-wrap">
    <div style="text-align:center;">
      <span style="font-size:0.78rem;font-weight:700;padding:4px 12px;border-radius:99px;background:rgba(251,191,36,0.14);color:#fbbf24;border:1px solid rgba(251,191,36,0.35);">
        ⚖️ {html.escape(j['region'])} • Statutory Recovery &amp; Demand Guide
      </span>
      <h1 tabindex="-1" style="font-size:1.95rem;margin:14px 0 10px;">{html.escape(j['title'])}</h1>
      <p style="color:#94a3b8;max-width:740px;margin:0 auto;font-size:0.95rem;">{html.escape(j['summary'])}</p>
    </div>

    <section class="lp-card" aria-labelledby="statuteHeading">
      <h2 id="statuteHeading" style="font-size:1.15rem;margin:0 0 8px;">Statutory Summary &amp; Penalties</h2>
      <table class="lp-table">
        <caption>Key statutory rules for {html.escape(j['region'])}</caption>
        <tbody>
          <tr><th scope="row">Jurisdiction</th><td>{html.escape(j['region'])}</td></tr>
          <tr><th scope="row">Governing Statute</th><td>{html.escape(j['statute'])}</td></tr>
          <tr><th scope="row">Payment Deadline</th><td>{html.escape(j['deadline'])}</td></tr>
          <tr><th scope="row">Statutory Remedies</th><td><strong style="color:#34d399;">{html.escape(j['penalty'])}</strong></td></tr>
        </tbody>
      </table>

      <div class="btn-row">
        <a href="{html.escape(j['tool_url'])}" class="btn btn-primary" style="min-height:44px;display:inline-flex;align-items:center;text-decoration:none;">Calculate Your Claim Free &rarr;</a>
        <a href="/payment-recovery" class="btn-sm" style="text-decoration:none;">Open Multi-Region Demand Studio</a>
        <a href="/solutions" class="btn-sm" style="text-decoration:none;border-color:rgba(16,185,129,0.45);color:#34d399;">Rebrand for Your Law/CA Firm ($29)</a>
      </div>

      <p style="color:#64748b;font-size:0.78rem;margin:14px 0 0;">
        <strong>Non-Legal-Advice Notice:</strong> Educational statutory summary only; verify final demand figures with a qualified attorney or CPA in your jurisdiction.
      </p>
    </section>

    <section class="lp-card" aria-labelledby="otherRegionsHeading">
      <h2 id="otherRegionsHeading" style="font-size:1.05rem;margin:0 0 10px;">Other Late-Payment Jurisdictions</h2>
      <div class="btn-row">
        {siblings}
      </div>
    </section>
  </main>

  <footer style="text-align:center;padding:24px 16px;color:#64748b;font-size:0.82rem;border-top:1px solid rgba(255,255,255,0.08);">
    <p style="margin:0;">IT Solutions Global • ClaimForge Late-Payment Recovery Suite • <a href="/solutions" style="color:#38bdf8;">Commercial Licensing</a></p>
  </footer>
  <script src="../whitelabel.js"></script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "7deae0c9b78349ccb96e62cf3c56e747"}'></script>
</body>
</html>
"""


def build_hub() -> str:
    cards = []
    for j in LATE_PAY_JURISDICTIONS:
        cards.append(
            f'<a href="/late-pay/{html.escape(j["slug"])}" style="text-decoration:none;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:14px;display:block;">'
            f'<strong style="color:#fbbf24;font-size:0.95rem;">{html.escape(j["region"])} — {html.escape(j["statute"])}</strong>'
            f'<div style="font-size:0.78rem;color:#cbd5e1;margin-top:6px;">{html.escape(j["penalty"])}</div>'
            f'</a>'
        )
    cards_html = "\n        ".join(cards)
    index_json = json.dumps([j["slug"] for j in LATE_PAY_JURISDICTIONS])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Freelance &amp; B2B Late Payment Statute Directory (US, UK, EU, India MSME) | ClaimForge</title>
  <meta name="description" content="Statutory late-payment interest, 2x double damages, and demand notice guides across NY FIFA, CA SB 988, IL FWPA, India MSME 43B(h), UK 1998 Act, and EU 2011/7/EU.">
  <meta name="theme-color" content="#06080d">
  <link rel="canonical" href="https://itsolutions-global.vercel.app/late-pay-guides">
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
    .hub-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 14px; margin-top: 24px; text-align: left; }}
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
          <span class="brand-sub">ClaimForge Statutory Directory</span>
        </div>
      </a>
      <nav aria-label="Primary" class="nav-actions">
        <a href="index.html" class="btn-nav">&larr; All Tools</a>
        <a href="payment-recovery.html" class="btn-nav">ClaimForge</a>
        <a href="solutions.html" class="btn-nav" style="color:#34d399;border-color:rgba(16,185,129,0.45);font-weight:700;">💼 White-Label Keys</a>
      </nav>
    </div>
  </header>

  <main id="main-content" class="hub-wrap">
    <div style="text-align:center;">
      <span style="font-size:0.78rem;font-weight:700;padding:4px 12px;border-radius:99px;background:rgba(251,191,36,0.14);color:#fbbf24;border:1px solid rgba(251,191,36,0.35);">
        ⚖️ 7 Statutory Late-Payment &amp; Recovery Guides • US, UK, EU &amp; India
      </span>
      <h1 tabindex="-1" style="font-size:2.05rem;margin:14px 0 10px;">Statutory <span class="gradient-text">Late-Payment Recovery</span> Directory</h1>
      <p style="color:#94a3b8;max-width:740px;margin:0 auto;font-size:0.95rem;">
        Select your client jurisdiction below to inspect statutory deadlines, penalties, and interest multipliers—or calculate and draft your demand letter in <a href="payment-recovery.html" style="color:#00f0ff;">ClaimForge</a>.
      </p>
    </div>

    <div class="hub-grid">
        {cards_html}
    </div>
  </main>

  <footer style="text-align:center;padding:24px 16px;color:#64748b;font-size:0.82rem;border-top:1px solid rgba(255,255,255,0.08);">
    <p style="margin:0;">IT Solutions Global • Non-Legal-Advice Recovery Triage • <a href="solutions.html" style="color:#38bdf8;">Commercial Licensing</a></p>
  </footer>
  <script src="whitelabel.js"></script>
  <script>
    const LATEPAY_GUIDE_INDEX = {index_json};
  </script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "7deae0c9b78349ccb96e62cf3c56e747"}'></script>
</body>
</html>
"""


def update_sitemap() -> int:
    xml_text = SITEMAP_PATH.read_text(encoding="utf-8")
    urls_to_add = ["https://itsolutions-global.vercel.app/late-pay-guides.html"] + [
        f"https://itsolutions-global.vercel.app/late-pay/{j['slug']}" for j in LATE_PAY_JURISDICTIONS
    ]
    blocks = []
    for u in urls_to_add:
        if f"<loc>{u}</loc>" in xml_text:
            continue
        blocks.append(
            f"  <url>\n"
            f"    <loc>{u}</loc>\n"
            f"    <lastmod>2026-12-11</lastmod>\n"
            f"    <changefreq>daily</changefreq>\n"
            f"    <priority>0.9</priority>\n"
            f"  </url>"
        )
    if blocks:
        xml_text = xml_text.replace("</urlset>", "\n".join(blocks) + "\n</urlset>")
        SITEMAP_PATH.write_text(xml_text, encoding="utf-8")
    return len(blocks)


def main() -> None:
    LATEPAY_DIR.mkdir(parents=True, exist_ok=True)
    for j in LATE_PAY_JURISDICTIONS:
        (LATEPAY_DIR / f"{j['slug']}.html").write_text(build_page(j), encoding="utf-8")
    (PORTAL_DIR / "late-pay-guides.html").write_text(build_hub(), encoding="utf-8")
    added = update_sitemap()
    print(f"Generated {len(LATE_PAY_JURISDICTIONS)} late-pay guides + hub (late-pay-guides.html). Added {added} sitemap URLs.")


if __name__ == "__main__":
    main()
