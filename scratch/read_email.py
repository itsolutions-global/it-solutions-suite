import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    ztab = [t for t in tabs if "zoho" in t.get("url", "")][0]
    async with websockets.connect(ztab["webSocketDebuggerUrl"]) as ws:
        # Find the specific row for POX
        expr = """
        (() => {
            const allElements = Array.from(document.querySelectorAll('*'));
            const target = allElements.find(el => el.innerText === 'POX sent you a message' || el.innerText.trim() === 'POX sent you a message');
            if (target) {
                target.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, view: window}));
                return {clicked: true, tag: target.tagName, text: target.innerText};
            }
            return {clicked: false};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Click:", json.loads(resp).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(2.5)

        expr2 = """
        (() => {
            const iframes = Array.from(document.querySelectorAll('iframe'));
            let iframeContent = '';
            for (const f of iframes) {
                try {
                    if (f.contentDocument && f.contentDocument.body) {
                        iframeContent += '\\n--- IFRAME ---\\n' + f.contentDocument.body.innerText;
                    }
                } catch(e) {}
            }
            return {
                url: window.location.href,
                bodySnippet: document.body.innerText.substring(0, 3000),
                iframeContent: iframeContent.substring(0, 3000)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr2, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        val = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print("\n--- BODY SNIPPET ---")
        print(val.get("bodySnippet")[:1500])
        print("\n--- IFRAME CONTENT ---")
        print(val.get("iframeContent")[:1500])

asyncio.run(main())
