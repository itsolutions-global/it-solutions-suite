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
            const sel = document.querySelector('select[name="licenseCost"]');
            if (!sel) return {error: 'select not found'};
            sel.value = 'c2dfe6f7-1ad7-44e2-b012-4698b6125321';
            sel.dispatchEvent(new Event('change', {bubbles: true}));
            sel.dispatchEvent(new Event('input', {bubbles: true}));

            // Find Submit your changes button
            const btns = Array.from(document.querySelectorAll('button'));
            const submitBtn = btns.find(b => b.innerText && b.innerText.includes('Submit your changes'));
            if (!submitBtn) return {error: 'submitBtn not found', newValue: sel.value};

            submitBtn.click();
            return {success: true, selectedValue: sel.value, selectedText: sel.options[sel.selectedIndex].text};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Submit result:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(4)

        expr2 = """
        (() => {
            return {
                url: window.location.href,
                title: document.title,
                snippet: document.body.innerText.substring(0, 1000)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print("\nPost-submit state:", json.loads(resp2).get("result", {}).get("result", {}).get("value"))

asyncio.run(main())
