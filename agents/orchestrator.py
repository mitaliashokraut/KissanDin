from agents.weather_agent import get_weather
from agents.crop_agent import get_crop_advice
from agents.memory_agent import save_chat, get_history
from tools.task_tool import add_task, get_tasks, complete_task
from tools.notes_tool import save_note, get_notes
from tools.calendar_tool import add_event, get_schedule
from ai.gemini import ask_ai

# ─── SUB-AGENT: Task Agent ───────────────────────────────────────────────────
def task_agent(user_id, message):
    msg = message.lower()
    if "add task" in msg or "task add" in msg or "kaam add" in msg:
        task = message.split("add task")[-1].strip() if "add task" in msg else message.split("task add")[-1].strip()
        return add_task(user_id, task)
    elif "my tasks" in msg or "tasks dikhao" in msg or "show tasks" in msg:
        return get_tasks(user_id)
    elif "complete task" in msg or "task done" in msg:
        try:
            task_id = int(''.join(filter(str.isdigit, message)))
            return complete_task(task_id)
        except:
            return "Task ID batao complete karne ke liye."
    return None

# ─── SUB-AGENT: Notes Agent ──────────────────────────────────────────────────
def notes_agent(user_id, message):
    msg = message.lower()
    if "save note" in msg or "note save" in msg or "note likho" in msg:
        note = message.split("save note")[-1].strip() if "save note" in msg else message.split("note likho")[-1].strip()
        return save_note(user_id, note)
    elif "my notes" in msg or "notes dikhao" in msg or "show notes" in msg:
        return get_notes(user_id)
    return None

# ─── SUB-AGENT: Calendar Agent ───────────────────────────────────────────────
def calendar_agent(user_id, message):
    msg = message.lower()
    if "add event" in msg or "schedule karo" in msg:
        parts = message.split("on")
        event = parts[0].replace("add event", "").replace("schedule karo", "").strip()
        date = parts[1].strip() if len(parts) > 1 else "TBD"
        return add_event(user_id, event, date)
    elif "my schedule" in msg or "schedule dikhao" in msg or "show schedule" in msg:
        return get_schedule(user_id)
    return None

# ─── SUB-AGENT: Crop Agent ───────────────────────────────────────────────────
def crop_agent(message):
    return get_crop_advice(message)

# ─── PRIMARY ORCHESTRATOR ─────────────────────────────────────────────────────
def orchestrator(user_id, message):
    if not message:
        return "Kuch message bhejo bhai 😅"

    # 1. Try each sub-agent first (tool-based responses)
    result = task_agent(user_id, message)
    if result:
        save_chat(user_id, message, result)
        return result

    result = notes_agent(user_id, message)
    if result:
        save_chat(user_id, message, result)
        return result

    result = calendar_agent(user_id, message)
    if result:
        save_chat(user_id, message, result)
        return result

    # 2. For farming/general queries — use AI with context from all tools
    history = get_history(user_id)
    weather = get_weather("Maharashtra")
    crop_advice = crop_agent(message)
    tasks = get_tasks(user_id)
    schedule = get_schedule(user_id)

    prompt = f"""
You are KisanDin AI — India's smartest farming assistant on WhatsApp.
You are a multi-agent system coordinating: crop advice, weather, tasks, notes, and calendar.

Farmer's message: {message}

Context from your sub-agents:
🌤 Weather Agent: {weather}
🌾 Crop Agent: {crop_advice}
📋 Task Agent: {tasks}
📅 Calendar Agent: {schedule}

Previous conversation:
{history}

Instructions:
- Reply in simple Hindi mixed with English (Hinglish)
- Be practical, warm, and helpful like a real Krishi advisor
- Keep reply under 5 lines for WhatsApp readability
- If farmer asks about tasks/notes/schedule, remind them to say "show tasks", "show notes", "show schedule"
"""

    try:
        ai_reply = ask_ai(prompt)
    except Exception as e:
        ai_reply = f"AI thodi der ke liye busy hai 🙏 Dobara try karo. ({str(e)})"

    save_chat(user_id, message, ai_reply)
    return ai_reply
