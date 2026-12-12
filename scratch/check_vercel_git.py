import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    vtab = [t for t in tabs if "vercel.com" in t.get("url", "")][0]
    async with websockets.connect(vtab["webSocketDebuggerUrl"]) as ws:
        req = {"id": 1, "method": "Page.navigate", "params": {"url": "https://vercel.com/itsolutions-global/it-solutions-global/settings/git"}}
        await ws.send(json.dumps(req))
        await ws.recv()
        await asyncio.sleep(3.5)

        expr = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                body: document.body.innerText.substring(0, 1500)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        val = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print("Title:", val.get("title"))
        print("URL:", val.get("url"))
        print("Body snippet:")
        print(val.get("body")[:1000])

asyncio.run(main())
