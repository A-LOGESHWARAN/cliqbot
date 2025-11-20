from db import get_conn


def get_daily_summary():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT task_title, deadline FROM tasks 
        WHERE created_at::date = CURRENT_DATE
    """)

    tasks = cur.fetchall()
    summary = "📌 *Daily Summary*\n\n"

    for t in tasks:
        summary += f"• {t[0]} — ⏰ {t[1]}\n"

    conn.close()
    return summary
