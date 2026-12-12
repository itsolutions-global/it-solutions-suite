import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    alt_tabs = [t for t in tabs if "alternativeto.net" in t.get("url", "")]
    if not alt_tabs:
        req = urllib.request.Request("http://localhost:9222/json/new?https://alternativeto.net/my-submissions/", data=b"", method="PUT")
        resp = urllib.request.urlopen(req)
        tab = json.loads(resp.read().decode())
        ws_url = tab["webSocketDebuggerUrl"]
        await asyncio.sleep(3)
    else:
        ws_url = alt_tabs[0]["webSocketDebuggerUrl"]
        async with websockets.connect(ws_url) as ws:
            req = {"id": 1, "method": "Page.navigate", "params": {"url": "https://alternativeto.net/my-submissions/"}}
            await ws.send(json.dumps(req))
            await ws.recv()
            await asyncio.sleep(3)

    async with websockets.connect(ws_url) as ws:
        expr = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                body: document.body.innerText.substring(0, 2000)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        val = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print("=== ALTERNATIVETO CURRENT STATUS ===")
        print(val.get("title"))
        print(val.get("url"))
        print(val.get("body"))

asyncio.run(main())
