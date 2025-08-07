import requests
API_URL = "http://localhost:8080/generate"
def ask_gpt(prompt, max_new_tokens=256, temperature=0.7, top_p=0.9):
    payload = {
        "prompt": prompt,
        "max_new_tokens": max_new_tokens,
        "temperature": temperature,
        "top_p": top_p
    }
    r = requests.post(API_URL, json=payload, timeout=120)
    r.raise_for_status()
    return r.json()['response']
