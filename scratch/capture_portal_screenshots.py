import asyncio
import base64
import json
import os
import urllib.request
import websockets

PAGES = [
    ("https://itsolutions-global-it-solutions-suite.static.hf.space/contract-scanner.html", "clauseguard-scanner.png"),
    ("https://itsolutions-global-it-solutions-suite.static.hf.space/invoice-extractor.html", "docupulse-extractor.png"),
    ("https://itsolutions-global-it-solutions-suite.static.hf.space/meeting-followup.html", "echostream-copilot.png"),
]

async def capture_all():
    os.makedirs("company/growth/portal/screenshots", exist_ok=True)
    req = urllib.request.Request("http://localhost:9222/json/new?about:blank", data=b"", method="PUT")
    resp = urllib.request.urlopen(req)
    tab = json.loads(resp.read().decode())
    tab_id = tab["id"]
    ws_url = tab["webSocketDebuggerUrl"]
    
    async with websockets.connect(ws_url) as ws:
        # Set viewport
        await ws.send(json.dumps({
            "id": 1,
            "method": "Emulation.setDeviceMetricsOverride",
            "params": {"width": 1280, "height": 800, "deviceScaleFactor": 1, "mobile": False}
        }))
        await ws.recv()
        
        for url, fname in PAGES:
            print(f"Navigating to {url}...")
            await ws.send(json.dumps({"id": 2, "method": "Page.navigate", "params": {"url": url}}))
            await ws.recv()
            await asyncio.sleep(3)
            
            # Click sample button if available to show rich output
            click_expr = """
            (() => {
                const b = document.querySelector('.btn-sample, button');
                if (b) b.click();
            })()
            """
            await ws.send(json.dumps({"id": 3, "method": "Runtime.evaluate", "params": {"expression": click_expr}}))
            await ws.recv()
            await asyncio.sleep(1)
            
            # Screenshot
            await ws.send(json.dumps({"id": 4, "method": "Page.captureScreenshot", "params": {"format": "png"}}))
            shot_resp = json.loads(await ws.recv())
            b64_data = shot_resp.get("result", {}).get("data", "")
            if b64_data:
                out_path = os.path.join("company/growth/portal/screenshots", fname)
                with open(out_path, "wb") as f:
                    f.write(base64.b64decode(b64_data))
                print(f"Saved screenshot: {out_path} ({len(b64_data)} bytes)")
                
    # Close temporary tab
    try:
        urllib.request.urlopen(f"http://localhost:9222/json/close/{tab_id}")
    except Exception:
        pass
    print("Done capturing screenshots!")

if __name__ == "__main__":
    asyncio.run(capture_all())
