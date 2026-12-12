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
            // Find tag input
            const tagInput = document.getElementById('react-select-tags-input') || document.querySelector('input[id*="tags"]');
            
            // Find all react-select inputs
            const reactSelects = Array.from(document.querySelectorAll('input[id*="react-select"]')).map(el => ({
                id: el.id,
                placeholder: el.placeholder,
                value: el.value,
                parentText: el.closest('div[class*="container"], .form-group, fieldset') ? el.closest('div[class*="container"], .form-group, fieldset').innerText.split('\\n')[0] : ''
            }));
            
            // Check icon and screenshot inputs
            const iconInp = document.getElementById('addIconByUrl');
            const shotInp = document.getElementById('addScreenshotByUrl');
            
            // Current screenshots on page
            const existingImages = Array.from(document.querySelectorAll('img')).map(img => img.src).filter(s => !/avatar|logo/i.test(s));
            
            return {
                reactSelects,
                iconInputFound: !!iconInp,
                shotInputFound: !!shotInp,
                existingImages
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        data = json.loads(resp).get("result", {}).get("result", {}).get("value")
        print(json.dumps(data, indent=2))

if __name__ == "__main__":
    asyncio.run(main())
