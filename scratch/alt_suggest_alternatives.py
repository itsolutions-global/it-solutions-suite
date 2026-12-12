import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    alt_tab = [t for t in tabs if 'alternativeto.net' in t.get('url', '')][0]
    ws_url = alt_tab['webSocketDebuggerUrl']
    
    async with websockets.connect(ws_url) as ws:
        click_js = """
        (() => {
            const btn = Array.from(document.querySelectorAll('button, a')).find(b => b.innerText && b.innerText.includes('Submit 2 alternatives'));
            if (btn) {
                btn.click();
                return 'Clicked: ' + btn.tagName + ' / ' + btn.innerText;
            }
            return 'Not found';
        })()
        """
        await ws.send(json.dumps({'id': 1, 'method': 'Runtime.evaluate', 'params': {'expression': click_js}}))
        res = json.loads(await ws.recv())
        print(res['result']['result'].get('value', ''))
        
        await asyncio.sleep(3)
        
        # Check current URL and page text
        await ws.send(json.dumps({'id': 2, 'method': 'Runtime.evaluate', 'params': {'expression': 'window.location.href + "\\n\\n" + document.body.innerText'}}))
        res2 = json.loads(await ws.recv())
        print("\nPage text after submitting alternatives:")
        print(res2['result']['result'].get('value', '')[:2000])

if __name__ == '__main__':
    asyncio.run(main())
