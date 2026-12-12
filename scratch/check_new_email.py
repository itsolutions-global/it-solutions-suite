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
            const rows = Array.from(document.querySelectorAll('tr, .zmListRow, .zmRow, .zmListItm'));
            const emails = [];
            rows.forEach(r => {
                const text = r.innerText.trim();
                if (text && text.length > 5) {
                    const lines = text.split('\\n').map(l => l.trim()).filter(Boolean);
                    emails.push({
                        sender: lines[0] || '',
                        subject: lines[1] || '',
                        date: lines[2] || '',
                        fullText: text.replace(/\\s+/g, ' ').substring(0, 200)
                    });
                }
            });
            return {
                title: document.title,
                count: emails.length,
                topEmails: emails.slice(0, 5)
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print(json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
