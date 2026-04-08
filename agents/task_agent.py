import sqlite3

conn = sqlite3.connect("kisandin.db", check_same_thread=False)
cursor = conn.cursor()

def add_task(user, task):
    cursor.execute("INSERT INTO tasks (user, task) VALUES (?, ?)", (user, task))
    conn.commit()

def get_tasks(user):
    cursor.execute("SELECT task FROM tasks WHERE user=?", (user,))
    return [row[0] for row in cursor.fetchall()]
