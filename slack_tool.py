import os
import requests
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")
def send_slack_alert(message):
    payload = {"text": message}
    r = requests.post(SLACK_WEBHOOK_URL, json=payload)
    r.raise_for_status()
