import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    alt_tabs = [t for t in tabs if "alternativeto.net" in t.get("url", "")]
    if not alt_tabs:
        print("No AlternativeTo tab found!")
        return
    alt_tab = alt_tabs[0]
    async with websockets.connect(alt_tab["webSocketDebuggerUrl"]) as ws:
        expr = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                text: document.body.innerText.substring(0, 1500)
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        data = json.loads(resp).get("result", {}).get("result", {}).get("value")
        print(f"Title: {data.get('title')}")
        print(f"URL: {data.get('url')}")
        print("Text snippet:")
        print(data.get("text")[:1000])

asyncio.run(main())
