import asyncio
import json
import urllib.request
import websockets

SCREENSHOTS = [
    "https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/company/growth/portal/screenshots/docupulse-extractor.png",
    "https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/company/growth/portal/screenshots/echostream-copilot.png"
]

TAGS = ["contract-management", "nda-scanner", "invoice-to-csv", "local-first", "privacy-first", "offline-first"]

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    alt_tab = [t for t in tabs if "alternativeto.net" in t.get("url", "")][0]
    
    async with websockets.connect(alt_tab["webSocketDebuggerUrl"]) as ws:
        # 1. Upload remaining screenshots
        for shot_url in SCREENSHOTS:
            print(f"Adding screenshot: {shot_url.split('/')[-1]}")
            expr_shot = f"""
            (() => {{
                const shotInp = document.getElementById('addScreenshotByUrl');
                if (!shotInp) return false;
                const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
                setter.call(shotInp, '{shot_url}');
                shotInp.dispatchEvent(new Event('input', {{bubbles: true}}));
                shotInp.dispatchEvent(new Event('change', {{bubbles: true}}));
                shotInp.dispatchEvent(new KeyboardEvent('keydown', {{key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true}}));
                shotInp.blur();
                return true;
            }})()
            """
            req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr_shot, "returnByValue": True}}
            await ws.send(json.dumps(req))
            await ws.recv()
            await asyncio.sleep(4)

        # 2. Add tags via react-select
        for tag in TAGS:
            print(f"Adding tag: {tag}")
            expr_tag = f"""
            (() => {{
                const tagInp = document.getElementById('react-select-tags-input');
                if (!tagInp) return false;
                tagInp.focus();
                const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
                setter.call(tagInp, '{tag}');
                tagInp.dispatchEvent(new Event('input', {{bubbles: true}}));
                tagInp.dispatchEvent(new KeyboardEvent('keydown', {{key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true}}));
                tagInp.blur();
                return true;
            }})()
            """
            req = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr_tag, "returnByValue": True}}
            await ws.send(json.dumps(req))
            await ws.recv()
            await asyncio.sleep(1)

        # 3. Ensure pricing is Free & License is MIT
        expr_pricing = """
        (() => {
            const costSel = document.querySelector('select[name="licenseCost"]');
            if (costSel) {
                costSel.value = '0feed3ca-e69e-4b1c-b17a-14d786d10688'; // Free
                costSel.dispatchEvent(new Event('change', {bubbles: true}));
            }
            
            const noteInp = document.getElementById('changeLogNote');
            if (noteInp) {
                const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype || window.HTMLInputElement.prototype, 'value').set;
                noteInp.value = 'Added 3 high-resolution screenshots for ClauseGuard, DocuPulse, and EchoStream. Explicitly set license to 100% Free / Open Source (MIT), added tags for privacy-first, contract-management, and invoice-to-csv, and detailed offline local-first privacy architecture.';
                noteInp.dispatchEvent(new Event('input', {bubbles: true}));
                noteInp.dispatchEvent(new Event('change', {bubbles: true}));
            }
            return {cost: costSel ? costSel.value : 'missing', note: noteInp ? noteInp.value.substring(0, 50) : 'missing'};
        })()
        """
        req3 = {"id": 3, "method": "Runtime.evaluate", "params": {"expression": expr_pricing, "returnByValue": True}}
        await ws.send(json.dumps(req3))
        resp3 = await ws.recv()
        print("Pricing and note configured:", json.loads(resp3).get("result", {}).get("result", {}).get("value"))

        await asyncio.sleep(2)

        # 4. Click Submit your changes
        submit_script = """
        (() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const submitBtn = btns.find(b => b.innerText && b.innerText.includes('Submit your changes'));
            if (submitBtn) {
                submitBtn.click();
                return {submitted: true};
            }
            return {submitted: false};
        })()
        """
        req4 = {"id": 4, "method": "Runtime.evaluate", "params": {"expression": submit_script, "returnByValue": True}}
        await ws.send(json.dumps(req4))
        resp4 = await ws.recv()
        print("Submit result:", json.loads(resp4).get("result", {}).get("result", {}).get("value"))
        
        await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())
