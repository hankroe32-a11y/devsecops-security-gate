import json
import os
import requests

with open("trivy-results.json") as f:
    data = json.load(f)

critical = 0
high = 0

for result in data.get("Results", []):
    for vuln in result.get("Vulnerabilities", []):
      if vuln["Severity"] == "CRITICAL":
          critical += 1
      elif vuln["Severity"] == "HIGH":
          high += 1

if critical > 0 or high > 0:
    msg = f"SECURITY ALERT: Build Blocked! Found {critical} Critical and {high} High vulnerabilities." 
else:
    msg = "SECURITY CHECK PASSED: 0 Critical or High vulnerabilities found."

resp = requests.post(
    "https://webexapis.com/v1/messages",
    headers={"Authorization": f"Bearer {os.environ['WEBEX_TOKEN']}"},
    json={"roomId": os.environ["WEBEX_ROOM_ID"], "text": msg}
)
print("Webex status:", resp.status_code, resp.text)
print(msg)
