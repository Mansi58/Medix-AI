
import json
from datetime import datetime
FILE = "data/ai_history.json"

def save_history(inp, out):
    entry = {"time": datetime.utcnow().isoformat(), "input": inp, "output": out}
    try:
        with open(FILE) as f:
            data = json.load(f)
    except:
        data = []
    data.append(entry)
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)
