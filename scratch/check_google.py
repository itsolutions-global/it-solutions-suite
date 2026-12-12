import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    gtabs = [t for t in tabs if "google.com" in t.get("url", "")]
    if not gtabs:
        print("No Google tab found")
        return
    gtab = gtabs[0]
    async with websockets.connect(gtab["webSocketDebuggerUrl"]) as ws:
        expr = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                bodySnippet: document.body.innerText.substring(0, 500)
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print(json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
