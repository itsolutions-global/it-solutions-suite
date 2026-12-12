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
            const spans = Array.from(document.querySelectorAll('span'));
            const target = spans.find(s => s.textContent.trim() === 'POX sent you a message');
            if (!target) return {error: 'not found'};
            
            // Click the target and parent
            target.click();
            if (target.parentElement) target.parentElement.click();
            let p = target;
            for (let i = 0; i < 5; i++) {
                if (p.parentElement) {
                    p = p.parentElement;
                    p.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, view: window}));
                    p.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, cancelable: true, view: window}));
                    p.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, cancelable: true, view: window}));
                }
            }
            return {clicked: true, text: target.textContent};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Click result:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(3)

        expr2 = """
        (() => {
            // Find message body
            const iframes = Array.from(document.querySelectorAll('iframe'));
            const frameTexts = [];
            for (const f of iframes) {
                try {
                    frameTexts.push(f.contentDocument.body.innerText);
                } catch(e) {}
            }
            return {
                url: window.location.href,
                frameTexts: frameTexts.join('\\n--- FRAME ---\\n'),
                activeView: document.querySelector('.zmRightPanel, .zmMsgContainer, #msgContDiv, .zmMsgView')?.innerText || ''
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        val = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print("\n=== FRAME TEXTS ===")
        print(val.get("frameTexts"))
        print("\n=== ACTIVE VIEW ===")
        print(val.get("activeView")[:1500])

asyncio.run(main())
