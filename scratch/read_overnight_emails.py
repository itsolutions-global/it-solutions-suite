import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    ztab = [t for t in tabs if "zoho" in t.get("url", "")][0]
    async with websockets.connect(ztab["webSocketDebuggerUrl"]) as ws:
        # Navigate to unread list
        req = {"id": 1, "method": "Page.navigate", "params": {"url": "https://mail.zoho.in/zm/#mail/views/unread"}}
        await ws.send(json.dumps(req))
        await ws.recv()

        await asyncio.sleep(3.5)

        expr = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                bodySnippet: document.body.innerText.substring(0, 1500)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        val = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print("=== NEW EMAILS IN ZOHO INBOX ===")
        print(val.get("title"))
        print(val.get("bodySnippet"))

asyncio.run(main())
