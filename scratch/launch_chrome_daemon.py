import subprocess

cmd = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "--remote-debugging-port=9222",
    r"--user-data-dir=E:\It solution\data\browser_profile",
    "https://mail.zoho.in/zm/",
    "https://alternativeto.net/software/it-solutions-browser-studio/about/",
    "https://dev.to/dashboard",
    "https://itsolutions-global.vercel.app/",
]
subprocess.run(cmd)
