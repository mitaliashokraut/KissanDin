import sqlite3

conn = sqlite3.connect("kisandin.db", check_same_thread=False)
cursor = conn.cursor()

def add_event(user, event, date):
    cursor.execute("INSERT INTO schedule (user, event, event_date) VALUES (?, ?, ?)", (user, event, date))
    conn.commit()
    return f"📅 Event schedule ho gaya: {event} on {date}"

def get_schedule(user):
    cursor.execute("SELECT event, event_date FROM schedule WHERE user=? ORDER BY event_date ASC", (user,))
    rows = cursor.fetchall()
    if not rows:
        return "📅 Koi schedule nahi hai."
    result = "📅 Aapka schedule:\n"
    for row in rows:
        result += f"- {row[0]} → {row[1]}\n"
    return result
