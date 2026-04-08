import sqlite3

conn = sqlite3.connect("kisandin.db", check_same_thread=False)
cursor = conn.cursor()

def save_note(user, note):
    cursor.execute("INSERT INTO notes (user, note) VALUES (?, ?)", (user, note))
    conn.commit()
    return f"📝 Note save ho gaya!"

def get_notes(user):
    cursor.execute("SELECT note, created_at FROM notes WHERE user=? ORDER BY id DESC LIMIT 5", (user,))
    rows = cursor.fetchall()
    if not rows:
        return "📝 Koi notes nahi hain."
    result = "📝 Aapke notes:\n"
    for row in rows:
        result += f"- {row[0]} ({row[1]})\n"
    return result
