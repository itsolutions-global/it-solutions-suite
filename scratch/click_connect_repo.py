import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    vtab = [t for t in tabs if "vercel.com" in t.get("url", "")][0]
    async with websockets.connect(vtab["webSocketDebuggerUrl"]) as ws:
        expr = """
        (() => {
            const btns = Array.from(document.querySelectorAll('button, a')).filter(b => (b.innerText || '').trim() === 'Connect');
            if (btns.length > 0) {
                btns[0].click();
                return {clicked: true, tag: btns[0].tagName, text: btns[0].innerText};
            }
            return {clicked: false};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Click result:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(4)

        expr2 = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                body: document.body.innerText.substring(0, 1500)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        val = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print("\nPost-connect page:")
        print(val.get("title"), "|", val.get("url"))
        print(val.get("body")[:1000])

asyncio.run(main())
