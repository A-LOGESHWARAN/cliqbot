from db import get_conn
from config import CLIQ_BOT_TOKEN
import requests
from datetime import date

def send_to_cliq(channel, msg):
    url = f"https://cliq.zoho.com/api/v2/channels/{channel}/message"
    headers = {"Authorization": f"Zoho-oauthtoken {CLIQ_BOT_TOKEN}"}
    requests.post(url, json={"text": msg}, headers=headers)

def run_daily():
    today = date.today().strftime("%d %b").lower()

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT id, task_title, deadline, channel_id FROM tasks WHERE status='pending'")
    rows = cur.fetchall()

    for r in rows:
        task_id, title, deadline, channel = r
        if today in deadline.lower():
            send_to_cliq(channel, f"⏰ Reminder: *{title}* is due today!")

            cur.execute("UPDATE tasks SET status='done' WHERE id=%s", (task_id,))
            conn.commit()

    conn.close()
