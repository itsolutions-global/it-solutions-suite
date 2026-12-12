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

        await asyncio.sleep(3)

        expr = """
        (() => {
            const senders = Array.from(document.querySelectorAll('.zmLSenderName, [class*="Sender"]')).map(s => s.innerText.trim());
            const subjects = Array.from(document.querySelectorAll('.zmLSubject, [class*="Subject"]')).map(s => s.innerText.trim());
            const items = [];
            for (let i = 0; i < Math.min(senders.length, subjects.length); i++) {
                items.push({sender: senders[i], subject: subjects[i]});
            }
            return {
                title: document.title,
                url: window.location.href,
                items: items.slice(0, 8)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print(json.dumps(json.loads(resp2).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
