from flask import Flask, request, jsonify
from db import get_conn
from extractor import extract_deadline, extract_task_title, is_question, is_assignment
from config import CLIQ_BOT_TOKEN
import requests

app = Flask(__name__)

def send_to_cliq(channel_id, msg):
    url = f"https://cliq.zoho.com/api/v2/channels/{channel_id}/message"
    headers = {"Authorization": f"Zoho-oauthtoken {CLIQ_BOT_TOKEN}"}
    requests.post(url, json={"text": msg}, headers=headers)


@app.post("/cliqbot")
def cliqbot():
    data = request.json
    text = data.get("text", "")
    user = data.get("user", "unknown")
    channel = data.get("channel", "")

    conn = get_conn()
    cur = conn.cursor()

    # Save raw message
    cur.execute("""
        INSERT INTO messages (user_name, channel_id, full_text, type)
        VALUES (%s, %s, %s, %s)
    """, (user, channel, text, "message"))

    # Extract deadline
    deadline = extract_deadline(text)
    if deadline:
        task_title = extract_task_title(text)
        cur.execute("""
            INSERT INTO tasks (task_title, deadline, channel_id, user_name, status)
            VALUES (%s, %s, %s, %s, %s)
        """, (task_title, deadline, channel, user, "pending"))

        conn.commit()
        conn.close()

        return jsonify({"text": f"📝 Task Saved\n📌 {task_title}\n⏰ {deadline}"})

    conn.commit()
    conn.close()
    return jsonify({"text": "Message received."})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)