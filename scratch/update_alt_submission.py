import asyncio
import json
import urllib.request
import websockets

SCREENSHOT_URLS = [
    "https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/company/growth/portal/screenshots/clauseguard-scanner.png",
    "https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/company/growth/portal/screenshots/docupulse-extractor.png",
    "https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/company/growth/portal/screenshots/echostream-copilot.png"
]
ICON_URL = "https://raw.githubusercontent.com/itsolutions-global/it-solutions-suite/main/extensions/chrome-suite/icon128.png"

async def update_alt():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    alt_tab = [t for t in tabs if "alternativeto.net" in t.get("url", "")][0]
    
    async with websockets.connect(alt_tab["webSocketDebuggerUrl"]) as ws:
        # Check current URL
        await ws.send(json.dumps({"id": 1, "method": "Runtime.evaluate", "params": {"expression": "window.location.href", "returnByValue": True}}))
        curr_url = json.loads(await ws.recv()).get("result", {}).get("result", {}).get("value")
        print("Current URL:", curr_url)
        
        if "manage-item" not in curr_url:
            print("Navigating to manage-item...")
            await ws.send(json.dumps({"id": 2, "method": "Page.navigate", "params": {"url": "https://alternativeto.net/manage-item/?id=f78aac65-f21c-4b96-86f2-ba3542c9b627"}}))
            await ws.recv()
            await asyncio.sleep(4)
            
        script = f"""
        (() => {{
            // 1. Set License Cost to Free
            const costSel = document.querySelector('select[name="licenseCost"]');
            if (costSel) {{
                costSel.value = '0feed3ca-e69e-4b1c-b17a-14d786d10688'; // Free
                costSel.dispatchEvent(new Event('change', {{bubbles: true}}));
                costSel.dispatchEvent(new Event('input', {{bubbles: true}}));
            }}
            
            // 2. Set Icon URL
            const iconInp = document.getElementById('addIconByUrl');
            if (iconInp) {{
                iconInp.value = '{ICON_URL}';
                iconInp.dispatchEvent(new Event('change', {{bubbles: true}}));
                iconInp.dispatchEvent(new Event('input', {{bubbles: true}}));
                // Find adjacent upload / add button
                const btn = iconInp.parentElement ? iconInp.parentElement.querySelector('button') : null;
                if (btn) btn.click();
            }}
            
            // 3. Set Screenshot URL
            const shotInp = document.getElementById('addScreenshotByUrl');
            if (shotInp) {{
                shotInp.value = '{SCREENSHOT_URLS[0]}';
                shotInp.dispatchEvent(new Event('change', {{bubbles: true}}));
                shotInp.dispatchEvent(new Event('input', {{bubbles: true}}));
                const btn = shotInp.parentElement ? shotInp.parentElement.querySelector('button') : null;
                if (btn) btn.click();
            }}
            
            // 4. Fill Change Log Note
            const noteInp = document.getElementById('changeLogNote');
            if (noteInp) {{
                noteInp.value = 'Updated pricing model to 100% Free / Open Source (MIT), added icon URL, screenshots of ClauseGuard, DocuPulse, and EchoStream, and detailed offline local-first privacy specifications.';
                noteInp.dispatchEvent(new Event('change', {{bubbles: true}}));
                noteInp.dispatchEvent(new Event('input', {{bubbles: true}}));
            }}
            
            return {{
                cost: costSel ? costSel.value : 'missing',
                icon: iconInp ? iconInp.value : 'missing',
                shot: shotInp ? shotInp.value : 'missing',
                note: noteInp ? noteInp.value : 'missing'
            }};
        }})()
        """
        await ws.send(json.dumps({"id": 3, "method": "Runtime.evaluate", "params": {"expression": script, "returnByValue": True}}))
        fill_resp = json.loads(await ws.recv()).get("result", {}).get("result", {}).get("value")
        print("Fill status:", fill_resp)
        
        await asyncio.sleep(2)
        
        # Submit the changes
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
        await ws.send(json.dumps({"id": 4, "method": "Runtime.evaluate", "params": {"expression": submit_script, "returnByValue": True}}))
        sub_resp = json.loads(await ws.recv()).get("result", {}).get("result", {}).get("value")
        print("Submit action:", sub_resp)
        
        await asyncio.sleep(5)
        
        # Check current URL
        await ws.send(json.dumps({"id": 5, "method": "Runtime.evaluate", "params": {"expression": "window.location.href", "returnByValue": True}}))
        final_url = json.loads(await ws.recv()).get("result", {}).get("result", {}).get("value")
        print("Final URL after submit:", final_url)

if __name__ == "__main__":
    asyncio.run(update_alt())
