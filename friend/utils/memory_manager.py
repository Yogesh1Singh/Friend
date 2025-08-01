import json
import os

MEMORY_FILE = "yugh_memory.json"

def load_past_thoughts():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_thought(date, thought):
    thoughts = load_past_thoughts()
    thoughts[date] = thought
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(thoughts, file, indent=2)
