import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    alt_tab = [t for t in tabs if "alternativeto.net" in t.get("url", "")][0]
    async with websockets.connect(alt_tab["webSocketDebuggerUrl"]) as ws:
        expr = """
        (() => {
            const btn = Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes('Ask for another review'));
            return {
                buttonAttributes: btn ? Array.from(btn.attributes).map(a => `${a.name}="${a.value}"`) : null,
                buttonInnerHTML: btn ? btn.innerHTML : null,
                dialogs: Array.from(document.querySelectorAll('dialog, [role="dialog"], form')).map(d => ({
                    tag: d.tagName,
                    action: d.action || '',
                    text: d.innerText.substring(0, 300)
                }))
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print(json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
