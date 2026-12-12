import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    vtab = [t for t in tabs if "vercel.com" in t.get("url", "")][0]
    async with websockets.connect(vtab["webSocketDebuggerUrl"]) as ws:
        # Navigate back to settings/git
        req = {"id": 1, "method": "Page.navigate", "params": {"url": "https://vercel.com/itsolutions-global/it-solutions-global/settings/git"}}
        await ws.send(json.dumps(req))
        await ws.recv()
        await asyncio.sleep(3)

        expr = """
        (() => {
            const suiteEl = Array.from(document.querySelectorAll('*')).find(el => el.children.length === 0 && el.innerText.includes('it-solutions-suite'));
            if (!suiteEl) return {error: 'suiteEl not found'};
            let parent = suiteEl.parentElement;
            for (let i = 0; i < 5; i++) {
                if (parent) {
                    const btn = parent.querySelector('button');
                    if (btn) {
                        btn.click();
                        return {clickedBtn: true, btnText: btn.innerText};
                    }
                    parent = parent.parentElement;
                }
            }
            return {error: 'no button near suiteEl'};
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print("Click near suiteEl:", json.loads(resp2).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(4)

        expr3 = """
        (() => {
            return {
                title: document.title,
                url: window.location.href,
                body: document.body.innerText.substring(0, 1500)
            };
        })()
        """
        req3 = {"id": 3, "method": "Runtime.evaluate", "params": {"expression": expr3, "returnByValue": True}}
        await ws.send(json.dumps(req3))
        resp3 = await ws.recv()
        val = json.loads(resp3).get("result", {}).get("result", {}).get("value")
        print("\nPage state after clicking Connect:")
        print(val.get("title"))
        print(val.get("body")[:1000])

asyncio.run(main())
