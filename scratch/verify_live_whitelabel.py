import sys
import urllib.request
import json
import asyncio
import websockets

sys.path.insert(0, 'products')
from portal.whitelabel_issuer import issue_whitelabel_key

async def main():
    key = issue_whitelabel_key('APEXLEGAL', 'PRO')
    print("Python Issued Key:", key)
    tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:9222/json').read())
    v_tab = [t for t in tabs if 'vercel' in t.get('url', '')][0]
    async with websockets.connect(v_tab['webSocketDebuggerUrl']) as ws:
        await ws.send(json.dumps({'id': 1, 'method': 'Page.navigate', 'params': {'url': 'https://itsolutions-global.vercel.app/payment-recovery'}}))
        await ws.recv()
        await asyncio.sleep(3)
        js = f'window.ITSGWhiteLabel.verifyLicenseKey("{key}")'
        await ws.send(json.dumps({'id': 2, 'method': 'Runtime.evaluate', 'params': {'expression': js, 'returnByValue': True}}))
        res = json.loads(await ws.recv())
        print("Browser JS Verification Result:", res['result']['result'].get('value'))

if __name__ == '__main__':
    asyncio.run(main())
