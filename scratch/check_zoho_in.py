import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    zoho_tab = [t for t in tabs if 'zoho' in t.get('url', '').lower()][0]
    async with websockets.connect(zoho_tab['webSocketDebuggerUrl']) as ws:
        await asyncio.sleep(2)
        js = "document.body.innerText"
        await ws.send(json.dumps({'id': 1, 'method': 'Runtime.evaluate', 'params': {'expression': js, 'returnByValue': True}}))
        res = json.loads(await ws.recv())
        txt = res['result']['result'].get('value', '')
        print("=== Zoho Inbox Text ===")
        print(txt[:2500])

if __name__ == '__main__':
    asyncio.run(main())
