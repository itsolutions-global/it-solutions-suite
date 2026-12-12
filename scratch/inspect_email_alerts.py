import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    ztab = [t for t in tabs if "zoho" in t.get("url", "")][0]
    async with websockets.connect(ztab["webSocketDebuggerUrl"]) as ws:
        expr = """
        (() => {
            const spans = Array.from(document.querySelectorAll('span, p, a, div')).filter(el => {
                const t = el.textContent || '';
                return t.includes('require 2FA') || t.includes('confirm your email');
            });
            return spans.map(s => s.textContent.trim().substring(0, 150));
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Matches:", json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
