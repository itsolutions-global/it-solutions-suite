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
            const allRadios = Array.from(document.querySelectorAll('input[type="radio"]')).map(r => ({
                name: r.name,
                value: r.value,
                id: r.id,
                label: r.parentElement ? r.parentElement.innerText.trim() : '',
                checked: r.checked
            }));
            const allSelects = Array.from(document.querySelectorAll('select')).map(s => ({
                name: s.name,
                options: Array.from(s.options).map(o => ({val: o.value, text: o.text, selected: o.selected}))
            }));
            return {allRadios, allSelects};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print(json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
