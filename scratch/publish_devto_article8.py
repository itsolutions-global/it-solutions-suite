import asyncio
import json
import urllib.request
import websockets

ARTICLE_TITLE = "Catching SaaS Data Lock-In, Unilateral Sub-Processors & Reverse-Charge VAT Errors Locally"

ARTICLE_BODY = """When agencies, freelancers, and B2B founders review vendor MSAs or cross-border invoices, three subtle traps slip past standard templates:

1. **Unilateral Sub-Processor Changes**: Vendor agreements that let the provider add AI or cloud sub-processors *"without prior notice or right to object"* (violating GDPR Art. 28(2)).
2. **Post-Termination Data Lock-In**: Clauses stating *"no obligation to export customer data"* or charging extra fees to retrieve your own JSON/CSV records on exit.
3. **Reverse-Charge VAT Billing Errors**: Cross-border B2B invoices that state *EU/UK VAT Reverse Charge* in the footer while still erroneously adding 19%–20% VAT to the total.

Here is how we detect all three deterministically in zero-dependency browser JS and pure Python standard library—with zero cloud uploads.

---

### 1. Client-Side Contract & Invoice Heuristics

```javascript
// SaaS Sub-Processor & Data Lock-In Rules (ClauseGuard)
const SAAS_TRAPS = [
  {
    id: 'CLG-UNILATERAL-SUBPROCESSOR-CHANGE',
    regex: /engage\\s+new\\s+sub-?processors?\\s+without\\s+prior\\s+notice|change\\s+sub-?processors?\\s+without\\s+notifying/i
  },
  {
    id: 'CLG-DATA-LOCKIN-NO-EXPORT',
    regex: /no\\s+obligation\\s+to\\s+(?:return|export)\\s+customer\\s+data|delete\\s+all\\s+customer\\s+data\\s+immediately\\s+upon\\s+termination/i
  }
];

// Reverse-Charge VAT Anomaly Check (DocuPulse)
function checkReverseChargeAnomaly(invoiceText, extractedTax) {
  const isReverseCharge = /\\breverse\\s+charge\\b/i.test(invoiceText);
  return isReverseCharge && extractedTax > 0;
}
```

---

### 2. Run Locally via Python CLI or Browser Studio

* **ClauseGuard Contract & SaaS MSA Scanner:** [https://itsolutions-global.vercel.app/contract-scanner](https://itsolutions-global.vercel.app/contract-scanner)
* **DocuPulse Invoice, Reverse-Charge VAT & CSV Extractor:** [https://itsolutions-global.vercel.app/invoice-extractor](https://itsolutions-global.vercel.app/invoice-extractor)
* **Statutory Late-Payment Recovery (MSME 43B(h), UK 1998, EU 2011/7/EU, US 2x):** [https://itsolutions-global.vercel.app/payment-recovery](https://itsolutions-global.vercel.app/payment-recovery)
* **White-Label Licensing for Agencies, CAs & Law Firms:** [https://itsolutions-global.vercel.app/solutions](https://itsolutions-global.vercel.app/solutions)
* **Python CLI (`pip install it-solutions-suite`):** [PyPI](https://pypi.org/project/it-solutions-suite/) • [GitHub](https://github.com/itsolutions-global/it-solutions-suite)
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
                        "tags": ["javascript", "python", "saas", "opensource"],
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
                        "id": 90,
                        "method": "Runtime.evaluate",
                        "params": {"expression": js, "awaitPromise": True, "returnByValue": True},
                    }
                )
            )
            for _ in range(25):
                res = json.loads(await asyncio.wait_for(ws.recv(), timeout=12.0))
                if res.get("id") == 90:
                    print("Dev.to Publish Result:", json.dumps(res["result"]["result"].get("value"), indent=2))
                    break
    finally:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:9222/json/close/{tab_id}", timeout=3)
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())
