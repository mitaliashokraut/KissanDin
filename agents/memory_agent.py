import sqlite3

conn = sqlite3.connect("kisandin.db", check_same_thread=False)
cursor = conn.cursor()

def save_chat(user_id, message, response):
    cursor.execute(
        "INSERT INTO chat (user_id, message, response) VALUES (?, ?, ?)",
        (user_id, message, response)
    )
    conn.commit()

def get_history(user_id):
    cursor.execute(
        "SELECT message, response FROM chat WHERE user_id=? ORDER BY id DESC LIMIT 5",
        (user_id,)
    )
    rows = cursor.fetchall()
    history = ""
    for msg, res in reversed(rows):
        history += f"User: {msg}\nAI: {res}\n"
    return history
