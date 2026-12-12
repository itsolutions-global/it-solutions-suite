import asyncio
import json
import urllib.request
import websockets

ARTICLE_TITLE = "Auditing CycloneDX v1.5 SBOMs for AGPL & SSPL Copyleft Traps in Pure Python & JS"

ARTICLE_BODY = """Generating a CycloneDX v1.5 SBOM is only half of supply-chain governance. During enterprise procurement or M&A technical due diligence, the next question is always:

> *"Do any of your transitive npm, PyPI, Go, or Cargo dependencies carry **AGPL-3.0**, **SSPL-1.0**, or **GPL-2.0-only** copyleft licenses?"*

If you ship proprietary SaaS, a single `AGPL-3.0` or `SSPL-1.0` package in your dependency tree can trigger network-interaction source disclosure obligations. Here is a zero-dependency pattern to audit CycloneDX v1.5 SBOMs and `package-lock.json` manifests locally—both in browser JS and in pure Python stdlib.

---

### 1. Classify SPDX Identifiers by Distribution Target

Not every copyleft license is a blocker for every project. An `AGPL-3.0` dependency is a **BLOCKER** for proprietary SaaS or MIT libraries, but **COMPATIBLE** if your own project is already `GPL-3.0`.

```javascript
const OSS_LICENSE_RULES = {
  'AGPL-3.0':   { tier: 'Network Copyleft', prop: 'BLOCKER', perm: 'BLOCKER', gpl3: 'COMPATIBLE' },
  'SSPL-1.0':   { tier: 'Network Copyleft', prop: 'BLOCKER', perm: 'BLOCKER', gpl3: 'BLOCKER' },
  'GPL-3.0':    { tier: 'Strong Copyleft',  prop: 'BLOCKER', perm: 'BLOCKER', gpl3: 'COMPATIBLE' },
  'MPL-2.0':    { tier: 'Weak Copyleft',    prop: 'REVIEW',  perm: 'COMPATIBLE', gpl3: 'COMPATIBLE' },
  'MIT':        { tier: 'Permissive',       prop: 'PASS',    perm: 'PASS',    gpl3: 'PASS' },
  'APACHE-2.0': { tier: 'Permissive',       prop: 'PASS',    perm: 'PASS',    gpl3: 'PASS' }
};

function evaluateSpdx(spdx, targetModel = 'PROPRIETARY') {
  const rule = OSS_LICENSE_RULES[spdx.toUpperCase().replace(/\\s+/g, '')];
  if (!rule) return { tier: 'Unknown / Custom', verdict: 'REVIEW' };
  const key = targetModel === 'PROPRIETARY' ? 'prop' : (targetModel === 'PERMISSIVE' ? 'perm' : 'gpl3');
  return { tier: rule.tier, verdict: rule[key] };
}
```

---

### 2. Run It in CI/CD with Pure Python Stdlib (`v1.1.0`)

We added `LicenseAuditor` to **NexusShield** inside `it-solutions-suite` (100% Python 3.8+ standard library, zero external runtime dependencies):

```bash
pip install it-solutions-suite

# 1. Generate a CycloneDX v1.5 SBOM
it-solutions shield sbom . --output sbom.cdx.json

# 2. Audit the SBOM for proprietary SaaS copyleft blockers (exits 1 on BLOCKER)
it-solutions shield licenses sbom.cdx.json --model PROPRIETARY --json
```

---

### 3. Try the Free Browser Tools (Zero Server Uploads)

* **Open-Source License Compatibility & Copyleft Risk Checker (with `THIRD_PARTY_LICENSES.txt` export):** [https://itsolutions-global.vercel.app/oss-license-checker](https://itsolutions-global.vercel.app/oss-license-checker)
* **CycloneDX v1.5 SBOM Generator:** [https://itsolutions-global.vercel.app/sbom-generator](https://itsolutions-global.vercel.app/sbom-generator)
* **GitHub Actions Secret & SBOM Gate Generator:** [https://itsolutions-global.vercel.app/ci-security-gate-generator](https://itsolutions-global.vercel.app/ci-security-gate-generator)
* **Source & White-Label Commercial Licensing:** [GitHub](https://github.com/itsolutions-global/it-solutions-suite) • [PyPI](https://pypi.org/project/it-solutions-suite/) • [Commercial Desk](https://itsolutions-global.vercel.app/solutions)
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
                        "tags": ["security", "opensource", "python", "javascript"],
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
                        "id": 89,
                        "method": "Runtime.evaluate",
                        "params": {"expression": js, "awaitPromise": True, "returnByValue": True},
                    }
                )
            )
            for _ in range(25):
                res = json.loads(await asyncio.wait_for(ws.recv(), timeout=12.0))
                if res.get("id") == 89:
                    print("Dev.to Publish Result:", json.dumps(res["result"]["result"].get("value"), indent=2))
                    break
    finally:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:9222/json/close/{tab_id}", timeout=3)
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())
