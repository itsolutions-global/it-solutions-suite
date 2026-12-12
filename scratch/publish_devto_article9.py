import asyncio
import json
import urllib.request
import websockets

ARTICLE_TITLE = "Shipping a SaaS Without a Lawyer on Day 1: Local-First ToS, Privacy Policy, SOC 2 VSA & Milestone Schedule Generators"

ARTICLE_BODY = """When launching a B2B SaaS product or software consultancy, enterprise procurement immediately asks for four things before signing:

1. **Terms of Service & Uptime SLA** (with a 12-month fees-paid liability cap and 30-day data export guarantee).
2. **GDPR / CCPA Privacy Policy** (explicitly stating you do not sell data or train AI models on customer payloads).
3. **SOC 2 / SIG-Lite Vendor Security Assessment (VSA)** responses (truthfully attested, never hardcoded `PASS`).
4. **Milestone Payment Schedule** (for agency/custom SOW work with deposit locks and pause rights).

Instead of copying outdated static blog templates or uploading confidential details to SaaS form-builders, you can generate all four deterministically in zero-dependency browser JS:

```javascript
const TOS_CLAUSE_KEYS = ['LICENSE', 'FEES', 'IP_AND_DATA', 'SLA', 'LIABILITY', 'GOVERNING_LAW'];

const MILESTONE_SPLITS = {
  '50-25-25': [
    { label: 'Kickoff Deposit', pct: 0.50 },
    { label: 'Midpoint Sign-Off (Net 7)', pct: 0.25 },
    { label: 'Final Delivery & IP Release (Net 7)', pct: 0.25 }
  ]
};

function computeTranches(totalUsd, preset = '50-25-25') {
  return (MILESTONE_SPLITS[preset] || []).map((row) => ({
    label: row.label,
    amountUsd: Math.round(totalUsd * row.pct * 100) / 100
  }));
}
```

---

### Try the Free Local-First SaaS Launch Kit (Zero Cloud Uploads)

* **SaaS Terms of Service & SLA Generator:** [https://itsolutions-global.vercel.app/terms-of-service-generator](https://itsolutions-global.vercel.app/terms-of-service-generator)
* **SaaS Privacy Policy & AI Disclosure Generator:** [https://itsolutions-global.vercel.app/privacy-policy-generator](https://itsolutions-global.vercel.app/privacy-policy-generator)
* **SOC 2 & SIG-Lite Vendor Security Questionnaire:** [https://itsolutions-global.vercel.app/security-questionnaire-generator](https://itsolutions-global.vercel.app/security-questionnaire-generator)
* **Milestone & Retainer Payment Schedule Generator:** [https://itsolutions-global.vercel.app/retainer-schedule-generator](https://itsolutions-global.vercel.app/retainer-schedule-generator)
* **Open-Source SPDX License Compatibility Directory (23 Licenses):** [https://itsolutions-global.vercel.app/license-guides](https://itsolutions-global.vercel.app/license-guides)
* **White-Label Commercial Licensing ($29–$99 Perpetual):** [https://itsolutions-global.vercel.app/solutions](https://itsolutions-global.vercel.app/solutions)
* **Pure-Python CLI (`pip install it-solutions-suite`):** [PyPI](https://pypi.org/project/it-solutions-suite/) • [GitHub](https://github.com/itsolutions-global/it-solutions-suite)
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
                        "tags": ["saas", "startup", "javascript", "opensource"],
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
                        "id": 91,
                        "method": "Runtime.evaluate",
                        "params": {"expression": js, "awaitPromise": True, "returnByValue": True},
                    }
                )
            )
            for _ in range(25):
                res = json.loads(await asyncio.wait_for(ws.recv(), timeout=12.0))
                if res.get("id") == 91:
                    print("Dev.to Publish Result:", json.dumps(res["result"]["result"].get("value"), indent=2))
                    break
    finally:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:9222/json/close/{tab_id}", timeout=3)
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())
