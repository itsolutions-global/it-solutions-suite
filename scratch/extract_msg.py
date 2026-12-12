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
            const results = [];
            document.querySelectorAll('div, section, article, p, td').forEach(el => {
                if (el.children.length === 0 && el.innerText && el.innerText.length > 20) {
                    results.push(el.innerText.trim());
                }
            });
            return results;
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        lines = json.loads(resp).get("result", {}).get("result", {}).get("value", [])
        print(f"Total leaf text blocks: {len(lines)}")
        for i, l in enumerate(lines):
            if any(k in l.lower() for k in ["alternativeto", "pox", "message", "moderation", "submission", "review"]):
                print(f"[{i}]: {l}")

asyncio.run(main())
