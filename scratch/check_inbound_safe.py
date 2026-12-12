import asyncio
import json
import sys
import urllib.request
import websockets


async def eval_tab(tab, expression, do_reload=False, sleep_sec=9.5):
    try:
        async with websockets.connect(tab["webSocketDebuggerUrl"], open_timeout=3, close_timeout=2) as ws:
            if do_reload:
                await ws.send(json.dumps({"id": 50, "method": "Page.reload", "params": {"ignoreCache": False}}))
                await asyncio.sleep(sleep_sec)
            await ws.send(
                json.dumps(
                    {
                        "id": 99,
                        "method": "Runtime.evaluate",
                        "params": {"expression": expression, "returnByValue": True},
                    }
                )
            )
            for _ in range(25):
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=3.0))
                if msg.get("id") == 99:
                    return msg.get("result", {}).get("result", {}).get("value", "")
    except Exception as e:
        return f"[ERR: {e}]"
    return "[NO_MATCH]"


async def main():
    do_reload = "--reload" in sys.argv
    tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=4).read())
    seen_zoho = False
    seen_dev = False
    for t in tabs:
        url = t.get("url", "")
        if "mail.zoho.in" in url and not seen_zoho:
            seen_zoho = True
            print("=== ZOHO TOP UNREAD ===")
            print(await eval_tab(t, "document.body ? document.body.innerText.slice(0, 1400) : ''", do_reload=do_reload, sleep_sec=9.5))
        elif "dev.to/dashboard" in url and not seen_dev:
            seen_dev = True
            print("=== DEV.TO DASHBOARD ===")
            print(await eval_tab(t, "document.body ? document.body.innerText.slice(0, 1200) : ''", do_reload=do_reload, sleep_sec=4.0))


if __name__ == "__main__":
    asyncio.run(main())
