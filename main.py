import os
import dotenv
from google import genai

dotenv.load_dotenv()

client = genai.Client(api_key=os.getenv("Gemini_API"))
model_name = "gemini-3.5-flash-lite"
config = {"temperature": 0.0, "system_instruction": "You are a personal assistant that manages tasks, schedules, calendars, and reminders. Maintain task continuity and check availability before scheduling. Never assume details or fake completed actions. If the user explicitly says 'end', respond only with EXIT."}

memory = []
while True:
    user_input = input("User:")
    memory.append({"role": "user","parts":[{"text": user_input.strip()}]})
    try:
        response = client.models.generate_content(model=model_name,contents=memory,config=config)   
    except Exception as e:
        print("Error:", e)
        break
    
    print("Assistant:", response.text)
    if response.text.strip() == "EXIT":
        break
    memory.append({"role": "model","parts":[{"text": response.text}]})

