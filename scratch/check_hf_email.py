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
            const spans = Array.from(document.querySelectorAll('span, p, a, div')).filter(s => s.innerText && s.innerText.includes('Click this link to confirm your email address'));
            if (spans.length === 0) return {error: 'not found'};
            const target = spans[0];
            target.click();
            return {clicked: true, text: target.innerText};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Click result:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(2)

        expr2 = """
        (() => {
            const links = Array.from(document.querySelectorAll('a')).map(a => a.href).filter(h => h.includes('huggingface.co'));
            return links;
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print("HF Links in email:", json.loads(resp2).get("result", {}).get("result", {}).get("value"))

asyncio.run(main())
