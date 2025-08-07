import json
PERSONA_FILE = "persona.json"
def load_persona():
    try:
        with open(PERSONA_FILE, "r") as f:
            return json.load(f)
    except:
        return {}
def save_persona(persona):
    with open(PERSONA_FILE, "w") as f:
        json.dump(persona, f, indent=2)
def update_persona(key, value):
    p = load_persona()
    p[key] = value
    save_persona(p)
