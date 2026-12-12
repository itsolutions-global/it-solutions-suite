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
            const btns = Array.from(document.querySelectorAll('button, a')).filter(el => {
                const t = (el.innerText || el.textContent || '').trim();
                return t.toLowerCase().includes('ask for another review');
            });
            if (btns.length === 0) return {error: 'Button not found'};
            const btn = btns[0];
            btn.click();
            return {clicked: true, tag: btn.tagName, text: btn.innerText};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Click result:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(2)

        expr2 = """
        (() => {
            // Check if there is a confirmation modal
            const modals = Array.from(document.querySelectorAll('[role="dialog"], .modal, [class*="modal"], [class*="dialog"]'));
            const modalText = modals.map(m => m.innerText).join('\\n---\\n');
            // If there is a confirm button inside modal, click it
            const confirmBtn = Array.from(document.querySelectorAll('button')).find(b => {
                const t = b.innerText.toLowerCase().trim();
                return ['confirm', 'yes', 'ask for review', 'request review', 'submit'].some(k => t === k);
            });
            if (confirmBtn) {
                confirmBtn.click();
            }
            return {
                modalText,
                clickedConfirm: !!confirmBtn,
                bodySnippet: document.body.innerText.substring(0, 1000)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print("Modal/Confirm result:", json.loads(resp2).get("result", {}).get("result", {}).get("value"))

asyncio.run(main())
