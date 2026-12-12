import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    alt_tab = [t for t in tabs if 'alternativeto.net' in t.get('url', '')][0]
    ws_url = alt_tab['webSocketDebuggerUrl']
    
    async with websockets.connect(ws_url) as ws:
        await ws.send(json.dumps({
            'id': 1,
            'method': 'Page.navigate',
            'params': {'url': 'https://alternativeto.net/conversations/'}
        }))
        await ws.recv()
        await asyncio.sleep(3)
        
        await ws.send(json.dumps({'id': 2, 'method': 'Runtime.evaluate', 'params': {'expression': 'window.location.href + "\\n\\n" + document.body.innerText'}}))
        res = json.loads(await ws.recv())
        print(res['result']['result'].get('value', '')[:2000])

if __name__ == '__main__':
    asyncio.run(main())
