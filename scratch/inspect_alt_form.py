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
            const inputs = Array.from(document.querySelectorAll('input, select, textarea')).map(el => ({
                tag: el.tagName,
                type: el.type,
                name: el.name,
                id: el.id,
                value: el.value,
                checked: el.checked
            }));
            const selects = Array.from(document.querySelectorAll('select')).map(s => ({
                name: s.name,
                options: Array.from(s.options).map(o => ({val: o.value, text: o.text, selected: o.selected}))
            }));
            const radioOrChecks = Array.from(document.querySelectorAll('input[type="radio"], input[type="checkbox"]')).map(r => ({
                name: r.name,
                value: r.value,
                label: r.parentElement ? r.parentElement.innerText.trim() : '',
                checked: r.checked
            }));
            return {
                title: document.title,
                url: window.location.href,
                inputs: inputs.slice(0, 20),
                selects,
                radioOrChecks
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        data = json.loads(resp).get("result", {}).get("result", {}).get("value")
        print("Title:", data.get("title"))
        print("URL:", data.get("url"))
        print("\nSelects:", json.dumps(data.get("selects"), indent=2))
        print("\nRadios/Checks:", json.dumps(data.get("radioOrChecks"), indent=2))

asyncio.run(main())
