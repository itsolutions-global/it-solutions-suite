import asyncio
import json
import urllib.request
from pathlib import Path
import websockets

PORTAL_FILE = Path(r"e:\It solution\company\growth\portal\contract-scanner.html").as_uri()

async def main():
    # Open local file in new tab
    req = urllib.request.Request(f"http://localhost:9222/json/new?{PORTAL_FILE}", data=b"", method="PUT")
    resp = urllib.request.urlopen(req)
    tab = json.loads(resp.read().decode())
    ws_url = tab["webSocketDebuggerUrl"]
    tab_id = tab["id"]

    await asyncio.sleep(2)

    async with websockets.connect(ws_url) as ws:
        # Check floating pill and run a scan
        expr = """
        (() => {
            const pill = document.querySelector('.floating-feedback-pill');
            const pillVisible = pill && pill.innerText.includes('Feedback');
            
            // Load sample and run audit
            window.loadSampleContract('risky');
            window.runContractAudit();

            const fbCard = document.getElementById('toolFeedbackCard');
            const fbCardVisible = fbCard && fbCard.style.display !== 'none';

            // Test clicking sentiment
            window.submitSentiment('positive', 3, 1500);
            const drawer = document.getElementById('feedbackCommentDrawer');
            const drawerVisible = drawer && drawer.style.display !== 'none';

            return {
                pillVisible,
                fbCardVisible,
                drawerVisible,
                storedEvents: JSON.parse(localStorage.getItem('itsolutions_feedback_queue') || '[]')
            };
        })()
        """
        req_eval = {"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr, "returnByValue": True}}
        await ws.send(json.dumps(req_eval))
        res = await ws.recv()
        val = json.loads(res).get("result", {}).get("result", {}).get("value")
        print("UI Test Result:", json.dumps(val, indent=2))

    # Close the test tab
    urllib.request.urlopen(f"http://localhost:9222/json/close/{tab_id}")
    print("Test tab closed cleanly.")

asyncio.run(main())
