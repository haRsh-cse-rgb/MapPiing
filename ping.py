import requests
import time

url = "https://map-5lxf.onrender.com"  # <-- replace with your Render app URL

while True:
    try:
        r = requests.get(url)
        print(f"Pinged {url} - Status {r.status_code}")
    except Exception as e:
        print("Error:", e)
    time.sleep(60)  # ping every 1 min
