import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    alt_tab = [t for t in tabs if 'alternativeto.net' in t.get('url', '')][0]
    
    async with websockets.connect(alt_tab['webSocketDebuggerUrl']) as ws:
        await ws.send(json.dumps({
            'id': 1,
            'method': 'Page.navigate',
            'params': {'url': 'https://alternativeto.net/software/it-solutions-browser-studio/about/'}
        }))
        await ws.recv()
        await asyncio.sleep(3)
        
        js = """
        (() => {
            const costBox = Array.from(document.querySelectorAll('*')).find(el => el.innerText && el.innerText.includes('COST / LICENSE') && el.children.length === 0);
            const parent = costBox ? costBox.parentElement : null;
            return {
                title: document.title,
                costInfo: parent ? parent.innerText : 'null',
                bodySample: document.body.innerText.substring(0, 1200)
            };
        })()
        """
        await ws.send(json.dumps({'id': 2, 'method': 'Runtime.evaluate', 'params': {'expression': js, 'returnByValue': True}}))
        res = json.loads(await ws.recv())
        val = res['result']['result'].get('value', {})
        print("Page Title:", val.get('title'))
        print("Cost Info:", val.get('costInfo'))

if __name__ == '__main__':
    asyncio.run(main())
