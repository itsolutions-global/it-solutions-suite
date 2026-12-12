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
            const matches = [];
            document.querySelectorAll('*').forEach(el => {
                if (el.children.length === 0 && (el.textContent.includes('POX') || el.textContent.includes('alternativeto'))) {
                    matches.push({
                        tag: el.tagName,
                        className: el.className,
                        text: el.textContent.trim(),
                        rect: el.getBoundingClientRect()
                    });
                }
            });
            return matches;
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print(json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
