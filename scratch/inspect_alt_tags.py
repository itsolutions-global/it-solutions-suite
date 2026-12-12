import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    alt_tab = [t for t in tabs if "alternativeto.net" in t.get("url", "")][0]
    async with websockets.connect(alt_tab["webSocketDebuggerUrl"]) as ws:
        await ws.send(json.dumps({"id": 1, "method": "Page.navigate", "params": {"url": "https://alternativeto.net/manage-item/?id=f78aac65-f21c-4b96-86f2-ba3542c9b627"}}))
        await ws.recv()
        await asyncio.sleep(4)
        
        expr = """
        (() => {
            const allInputs = Array.from(document.querySelectorAll('input, select, textarea')).map(el => ({
                id: el.id,
                name: el.name,
                placeholder: el.placeholder,
                type: el.type,
                value: el.value,
                className: el.className
            }));
            
            const tags = Array.from(document.querySelectorAll('[class*="tag"], [class*="Tag"], .badge')).map(t => t.innerText.trim()).filter(Boolean);
            
            const images = Array.from(document.querySelectorAll('img')).map(img => ({
                src: img.src,
                alt: img.alt,
                className: img.className
            }));
            
            return {
                inputs: allInputs.filter(i => /tag|feature|alternative|competitor|app/i.test(i.id + ' ' + i.name + ' ' + i.placeholder + ' ' + i.className)),
                tags: tags.slice(0, 15),
                images: images.filter(i => !/avatar|logo/i.test(i.src)).slice(0, 10)
            };
        })()
        """
        req2 = {"id": 2, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req2))
        resp2 = await ws.recv()
        data = json.loads(resp2).get("result", {}).get("result", {}).get("value")
        print(json.dumps(data, indent=2))

if __name__ == "__main__":
    asyncio.run(main())
