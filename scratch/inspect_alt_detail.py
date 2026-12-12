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
            const radios = Array.from(document.querySelectorAll('input[type="radio"], input[type="checkbox"]')).map(r => ({
                name: r.name,
                id: r.id,
                value: r.value,
                label: r.parentElement ? r.parentElement.innerText.trim().replace(/\\n/g, ' ') : '',
                checked: r.checked
            }));
            const selects = Array.from(document.querySelectorAll('select')).map(s => ({
                name: s.name,
                id: s.id,
                options: Array.from(s.options).map(o => ({val: o.value, text: o.text, selected: o.selected}))
            }));
            const inputs = Array.from(document.querySelectorAll('input, textarea')).map(i => ({
                id: i.id,
                name: i.name,
                placeholder: i.placeholder,
                value: i.value
            }));
            return { radios, selects, inputs };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        data = json.loads(resp).get("result", {}).get("result", {}).get("value")
        print("Radios:", json.dumps(data.get("radios")[:15], indent=2))
        print("Selects:", json.dumps(data.get("selects"), indent=2))
        print("Inputs matching keywords:")
        for inp in data.get("inputs", []):
            label = f"{inp.get('name')} | {inp.get('id')} | {inp.get('placeholder')}"
            if any(k in label.lower() for k in ["tag", "feature", "license", "source", "platform", "note", "price", "cost"]):
                print(" -", inp)

if __name__ == "__main__":
    asyncio.run(main())
