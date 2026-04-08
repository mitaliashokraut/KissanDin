import sqlite3

conn = sqlite3.connect("kisandin.db", check_same_thread=False)
cursor = conn.cursor()

def add_task(user, task):
    cursor.execute("INSERT INTO tasks (user, task) VALUES (?, ?)", (user, task))
    conn.commit()
    return f"✅ Task added: {task}"

def get_tasks(user):
    cursor.execute("SELECT id, task, done FROM tasks WHERE user=?", (user,))
    rows = cursor.fetchall()
    if not rows:
        return "📋 Koi task nahi hai abhi."
    result = "📋 Aapke tasks:\n"
    for row in rows:
        status = "✅" if row[2] else "⏳"
        result += f"{status} [{row[0]}] {row[1]}\n"
    return result

def complete_task(task_id):
    cursor.execute("UPDATE tasks SET done=1 WHERE id=?", (task_id,))
    conn.commit()
    return f"✅ Task {task_id} complete mark ho gaya!"
