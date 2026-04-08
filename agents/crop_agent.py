def get_crop_advice(message):
    msg = message.lower()
    if any(w in msg for w in ["irrigation", "paani", "water"]):
        return "Agar mitti dry hai toh irrigation karo. Kal subah paani do 💧"
    elif any(w in msg for w in ["yellow", "leaf", "patta", "rang"]):
        return "Nutrient deficiency ho sakti hai. Zinc spray try karo 🌿"
    elif any(w in msg for w in ["pest", "keeda", "insect", "bug"]):
        return "Neem oil ya pesticide use karo. Subah ya shaam spray karo 🐛"
    elif any(w in msg for w in ["weather", "mausam", "rain", "barish"]):
        return "Mausam theek lag raha hai. Koi badi problem nahi 🌤"
    elif any(w in msg for w in ["task", "kaam", "reminder"]):
        return "Task management ke liye main aapki help karunga 📋"
    elif any(w in msg for w in ["note", "likho", "yaad"]):
        return "Note save karne ke liye ready hoon 📝"
    elif any(w in msg for w in ["schedule", "calendar", "date", "event"]):
        return "Schedule add kar sakte hain 📅"
    else:
        return "Aapki farming ke baare mein batao, main expert advice dunga 👍"
