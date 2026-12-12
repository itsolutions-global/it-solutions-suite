import asyncio
import json
import urllib.request
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen("http://localhost:9222/json").read().decode())
    ph_tab = [t for t in tabs if "producthunt.com" in t.get("url", "")][0]
    async with websockets.connect(ph_tab["webSocketDebuggerUrl"]) as ws:
        expr = """
        (() => {
            const body = document.body.innerText;
            const hasSignIn = body.includes('Sign in') || body.includes('Log in');
            const links = Array.from(document.querySelectorAll('a')).map(a => a.href);
            const userLink = links.find(h => h.includes('/@'));
            return {
                title: document.title,
                url: window.location.href,
                hasSignIn,
                userLink,
                snippet: body.substring(0, 500)
            };
        })()
        """
        req = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req))
        resp = await ws.recv()
        print(json.dumps(json.loads(resp).get("result", {}).get("result", {}).get("value"), indent=2))

asyncio.run(main())
