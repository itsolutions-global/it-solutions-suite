import urllib.request
import json
import asyncio
import websockets

async def main():
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    alt_tab = [t for t in tabs if 'alternativeto.net' in t.get('url', '')][0]
    ws_url = alt_tab['webSocketDebuggerUrl']
    
    async with websockets.connect(ws_url) as ws:
        # Set changeLogNote and click Submit your changes
        js = """
        (() => {
            const note = document.querySelector('#changeLogNote');
            if (note) {
                const nativeSetter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, "value").set;
                nativeSetter.call(note, 'Added official developer IT Solutions Global, comprehensive feature tags (productivity, offline, developer tools), and verified alternatives.');
                note.dispatchEvent(new Event('input', { bubbles: true }));
                note.dispatchEvent(new Event('change', { bubbles: true }));
            }
            
            const submitBtn = Array.from(document.querySelectorAll('button')).find(b => b.innerText && b.innerText.includes('Submit your changes'));
            if (submitBtn) {
                submitBtn.click();
                return 'Clicked Submit your changes';
            }
            return 'Submit button not found';
        })()
        """
        await ws.send(json.dumps({'id': 1, 'method': 'Runtime.evaluate', 'params': {'expression': js}}))
        res = json.loads(await ws.recv())
        print("Submit result:", res['result']['result'].get('value', ''))
        
        await asyncio.sleep(4)
        
        await ws.send(json.dumps({'id': 2, 'method': 'Runtime.evaluate', 'params': {'expression': 'window.location.href + "\\n\\n" + document.body.innerText'}}))
        res2 = json.loads(await ws.recv())
        print("\nPage text after submitting:")
        print(res2['result']['result'].get('value', '')[:2000])

if __name__ == '__main__':
    asyncio.run(main())
