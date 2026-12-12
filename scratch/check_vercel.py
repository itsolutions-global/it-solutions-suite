import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    v_tab = [t for t in tabs if 'vercel.com' in t.get('url', '')][0]
    ws_url = v_tab['webSocketDebuggerUrl']
    
    async with websockets.connect(ws_url) as ws:
        js = """
        (() => {
            return document.body.innerText;
        })()
        """
        await ws.send(json.dumps({'id': 1, 'method': 'Runtime.evaluate', 'params': {'expression': js}}))
        res = json.loads(await ws.recv())
        print(res['result']['result'].get('value', ''))

if __name__ == '__main__':
    asyncio.run(main())
