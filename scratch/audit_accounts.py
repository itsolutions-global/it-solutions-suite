import asyncio
import json
import urllib.request
import websockets
from pathlib import Path

WORKSPACE = Path(r"e:\It solution")
VAULT_FILE = WORKSPACE / "data" / "vault" / "credentials.json"

async def check_cdp_tab(ws_url, expr):
    async with websockets.connect(ws_url) as ws:
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        return json.loads(resp).get("result", {}).get("result", {}).get("value")

async def main():
    print("=== 1. AUDITING CREDENTIALS VAULT ===")
    vault = {}
    if VAULT_FILE.exists():
        vault = json.loads(VAULT_FILE.read_text(encoding="utf-8"))
        print(f"Vault contains credentials for: {list(vault.keys())}")
        for service, creds in vault.items():
            keys = list(creds.keys()) if isinstance(creds, dict) else type(creds)
            print(f"  - {service}: {keys}")
    else:
        print("Vault file does not exist!")

    print("\n=== 2. AUDITING BROWSER SESSIONS (CHROME CDP) ===")
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    page_tabs = [t for t in tabs if t.get("type") == "page"]
    for t in page_tabs:
        print(f"Tab: {t.get('title')} | {t.get('url')}")

    # Inspect Zoho Mail tab
    zoho_tabs = [t for t in page_tabs if "zoho" in t.get("url", "").lower()]
    if zoho_tabs:
        ztab = zoho_tabs[0]
        print(f"\nInspecting Zoho Mail ({ztab.get('title')}):")
        expr = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                bodyLen: document.body.innerText.length,
                textSnippet: document.body.innerText.substring(0, 1000)
            };
        })()
        """
        res = await check_cdp_tab(ztab["webSocketDebuggerUrl"], expr)
        print("Zoho Result:", json.dumps(res, indent=2))

asyncio.run(main())
