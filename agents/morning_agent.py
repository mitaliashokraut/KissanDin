from tools.farmer_tool import get_farmer

def morning_agent():
    farmer = get_farmer()

    return f"""
🌤 Good morning {farmer.name}!

📍 {farmer.location}
🌾 {farmer.crop} ({farmer.stage})

Aaj:
- Pest check karo
- Irrigation skip karo
- Shaam ko inspection karo

Main yaad dilau? 😊
"""
