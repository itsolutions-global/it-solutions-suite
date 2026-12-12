import asyncio
import json
import urllib.request
import websockets

ARTICLE_TITLE = "Generating GDPR Art. 28 DPAs & EU AI Act Art. 50 Notices in Pure Browser JS"

ARTICLE_BODY = """Every B2B SaaS founder or software agency closing a European enterprise deal hits the same procurement wall:

1. *"Please send your signed **GDPR Article 28 Data Processing Addendum (DPA)** with Annex I–III and EU SCCs (2021/914)."*
2. *"Confirm your AI feature's **EU AI Act (Regulation 2024/1689)** risk tier and **Article 50** transparency notice."*
3. *"Attach your **NIST SP 800-61 / SOC 2** Incident Response Plan."*

Copying static Word templates off random blogs—or worse, pasting your customer's name and sub-processor list into a third-party SaaS generator that harvests your vendor stack—creates unnecessary privacy and compliance risk.

Here is how to synthesize deterministic, **user-attested** compliance documents 100% locally in vanilla browser JavaScript (zero backend, zero tracking), plus free live tools you can use immediately.

---

### 1. Never Hardcode "YES (PASS)" — Use Truthful Control Attestation

A common anti-pattern in compliance generators is hardcoding `"YES (PASS)"` for security controls the user never verified. Instead, map each Annex II Technical & Organizational Measure (TOM) to an explicit checkbox and render `IMPLEMENTED` vs. `PLANNED / NOT APPLICABLE`:

```javascript
const DPA_TOM_DEFS = [
  { id: 'tomTls', label: 'Encryption in Transit & At Rest (TLS 1.2+/1.3 & AES-256)' },
  { id: 'tomMfa', label: 'Multi-Factor Authentication (MFA) & Least-Privilege RBAC' },
  { id: 'tomNoAi', label: 'Strict Prohibition on AI / ML Model Training with Controller Data' },
  { id: 'tomBackup', label: 'Encrypted Automated Backups & Annual Recovery Testing' },
  { id: 'tomSast', label: 'Continuous SAST Secret Scanning & CycloneDX v1.5 SBOM Governance' }
];

function buildAnnexII(checkboxState) {
  return DPA_TOM_DEFS.map((t, i) => {
    const active = Boolean(checkboxState[t.id]);
    return `${i + 1}. [${active ? 'IMPLEMENTED' : 'PLANNED / NOT APPLICABLE'}] ${t.label}`;
  }).join('\\n');
}
```

---

### 2. Deterministic EU AI Act (Reg 2024/1689) Tier Screening

For most B2B SaaS copilots and support bots, the real question buyers ask is whether the feature triggers **Article 5 (Prohibited)**, **Annex III (High-Risk: HR/recruitment, credit scoring, biometrics, critical infra)**, or **Article 50 (Transparency)**:

```javascript
function classifyEuAiAct({ prohibited, annexIII, interactiveOrSynthetic }) {
  if (prohibited) return 'PROHIBITED_PRACTICE_ARTICLE_5';
  if (annexIII) return 'HIGH_RISK_ANNEX_III';
  if (interactiveOrSynthetic) return 'TRANSPARENCY_REGULATED_ARTICLE_50';
  return 'MINIMAL_RISK_ARTICLE_95';
}
```

---

### Try All 4 Compliance Tools Live (100% Client-Side, MIT Open Source)

We packaged these deterministic generators—with Markdown export and optional firm white-labeling—so founders, DPOs, and consultancies can prepare procurement packs in 60 seconds without uploading data anywhere:

* **GDPR Article 28 DPA & Sub-Processor Generator:** [https://itsolutions-global.vercel.app/gdpr-dpa-generator](https://itsolutions-global.vercel.app/gdpr-dpa-generator)
* **EU AI Act Risk Classifier & Article 50 Disclosure Generator:** [https://itsolutions-global.vercel.app/eu-ai-act-checker](https://itsolutions-global.vercel.app/eu-ai-act-checker)
* **SOC 2 & NIST SP 800-61 Incident Response Plan Generator (GDPR 72h & CERT-In 6h SLAs):** [https://itsolutions-global.vercel.app/incident-response-generator](https://itsolutions-global.vercel.app/incident-response-generator)
* **Full 5-Part Enterprise Procurement Dossier + CycloneDX SBOM:** [https://itsolutions-global.vercel.app/compliance-dossier](https://itsolutions-global.vercel.app/compliance-dossier)
* **Pure-Python CLI (`v1.1.0`):** `pip install it-solutions-suite` ([PyPI](https://pypi.org/project/it-solutions-suite/) • [GitHub](https://github.com/itsolutions-global/it-solutions-suite))
"""


async def main():
    req = urllib.request.Request("http://127.0.0.1:9222/json/new?https://dev.to/new", data=b"", method="PUT")
    dev_tab = json.loads(urllib.request.urlopen(req, timeout=5).read())
    tab_id = dev_tab["id"]
    await asyncio.sleep(4.5)

    try:
        async with websockets.connect(dev_tab["webSocketDebuggerUrl"], open_timeout=5, close_timeout=5) as ws:
            payload_json = json.dumps(
                {
                    "article": {
                        "title": ARTICLE_TITLE,
                        "body_markdown": ARTICLE_BODY,
                        "published": True,
                        "tags": ["gdpr", "compliance", "javascript", "opensource"],
                    }
                }
            )

            js = f"""
            (async () => {{
                let csrf = document.querySelector('meta[name="csrf-token"]')?.content;
                if (!csrf) {{
                    const html = await (await fetch('/new')).text();
                    const m = html.match(/name="csrf-token"\\s+content="([^"]+)"/);
                    if (m) csrf = m[1];
                }}
                if (!csrf) return {{ error: 'No CSRF token found' }};
                const resp = await fetch('/articles', {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json',
                        'Accept': 'application/json',
                        'X-CSRF-Token': csrf
                    }},
                    body: {json.dumps(payload_json)}
                }});
                const data = await resp.json();
                return {{ status: resp.status, id: data.id, url: data.current_state_path || data.url || data }};
            }})()
            """
            await ws.send(
                json.dumps(
                    {
                        "id": 88,
                        "method": "Runtime.evaluate",
                        "params": {"expression": js, "awaitPromise": True, "returnByValue": True},
                    }
                )
            )
            for _ in range(25):
                res = json.loads(await asyncio.wait_for(ws.recv(), timeout=12.0))
                if res.get("id") == 88:
                    print("Dev.to Publish Result:", json.dumps(res["result"]["result"].get("value"), indent=2))
                    break
    finally:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:9222/json/close/{tab_id}", timeout=3)
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())
