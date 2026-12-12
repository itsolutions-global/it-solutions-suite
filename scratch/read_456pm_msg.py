import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    ztab = [t for t in tabs if "zoho" in t.get("url", "")][0]
    async with websockets.connect(ztab["webSocketDebuggerUrl"]) as ws:
        # Click the 4:56 PM message
        expr = """
        (() => {
            const timeEls = Array.from(document.querySelectorAll('*')).filter(el => el.innerText && el.innerText.includes('4:56 PM'));
            if (timeEls.length > 0) {
                const target = timeEls[0];
                target.click();
                if (target.parentElement) target.parentElement.click();
                return {clicked: true, text: target.innerText};
            }
            return {clicked: false};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Click result:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(3)

        expr2 = """
        (() => {
            const table = Array.from(document.querySelectorAll('table, .zmMsgContent, .msgContent')).find(t => t.innerText && t.innerText.includes('POX'));
            if (table) return table.innerText;
            return document.body.innerText.substring(0, 2000);
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print("\nMessage Body:\n", json.loads(resp2).get("result", {}).get("result", {}).get("value"))

asyncio.run(main())
