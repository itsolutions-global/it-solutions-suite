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
            const shotInp = document.getElementById('addScreenshotByUrl');
            if (!shotInp) return {error: 'not found'};
            shotInp.focus();
            
            // Set native value using descriptor
            const nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
            nativeInputValueSetter.call(shotInp, 'https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/company/growth/portal/screenshots/clauseguard-scanner.png');
            
            shotInp.dispatchEvent(new Event('input', {bubbles: true}));
            shotInp.dispatchEvent(new Event('change', {bubbles: true}));
            shotInp.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true}));
            shotInp.blur();
            return {success: true, value: shotInp.value};
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print("Pasted screenshot:", json.loads(resp).get("result", {}).get("result", {}).get("value"))
        
        await asyncio.sleep(6)
        
        check_expr = """
        (() => {
            const imgs = Array.from(document.querySelectorAll('img')).map(i => i.src);
            const previews = Array.from(document.querySelectorAll('[data-testid*="screenshot"], [class*="screenshot"], [class*="Screenshot"]')).map(el => el.innerHTML);
            return {
                imgs: imgs.slice(-6),
                previewCount: previews.length
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": check_expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        print("Post-paste check:", json.dumps(json.loads(resp2).get("result", {}).get("result", {}).get("value"), indent=2))

if __name__ == "__main__":
    asyncio.run(main())
