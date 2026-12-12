import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    dev_tab = [t for t in tabs if 'dev.to' in t.get('url', '')][0]
    async with websockets.connect(dev_tab['webSocketDebuggerUrl']) as ws:
        await ws.send(json.dumps({'id': 1, 'method': 'Page.navigate', 'params': {'url': 'https://dev.to/new'}}))
        await ws.recv()
        await asyncio.sleep(4)
        js = """
        (() => {
            const inputs = Array.from(document.querySelectorAll('textarea, input, button')).map(el => ({
                tag: el.tagName,
                id: el.id,
                name: el.name,
                placeholder: el.placeholder,
                text: (el.innerText || '').trim().slice(0, 40)
            }));
            const csrf = document.querySelector('meta[name="csrf-token"]')?.content;
            return {csrf: !!csrf, inputs};
        })()
        """
        await ws.send(json.dumps({'id': 2, 'method': 'Runtime.evaluate', 'params': {'expression': js, 'returnByValue': True}}))
        res = json.loads(await ws.recv())
        print(json.dumps(res['result']['result'].get('value'), indent=2))

if __name__ == '__main__':
    asyncio.run(main())
