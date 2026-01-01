import json
from datetime import datetime

MEMORY_FILE = "memory.json"

def save_memory(goal, decisions, analysis):
    try:
        with open(MEMORY_FILE, "r") as f:
            memory = json.load(f)
    except:
        memory = []

    memory.append({
        "goal": goal,
        "decisions": decisions,
        "analysis": analysis,
        "time": datetime.now().isoformat()
    })

    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)
