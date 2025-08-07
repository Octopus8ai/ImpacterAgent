# ImpacterAgent

**Autonomous, human-like digital worker for cloud and browser automation powered by GPT-OSS.**

---

## 🚀 Features

- **Human-like digital agent:** Operates with modular "eyes, hands, and brain"—uses your GPT-OSS-120B LLM for all reasoning.
- **Persona-driven:** Define and swap agent personas in `persona.json` (e.g., Bookkeeper, Customer Service Rep, Sales, Dater).
- **Modular plugins:** Includes browser automation, OCR, CLI, Slack alerts, memory/logging, and a self-improvement engine.
- **Self-improving code:** Agent can propose improvements to its own plugins (requires human review for deployment).
- **Works 24/7:** Run in a loop or command interactively via CLI.
- **Slack integration:** Agent alerts you whenever it hits a limitation, risk, or needs human review.
- **Easy extension:** Add more plugins (email, Stripe, voice, scheduling, etc.) as needed.

---

## 🛠️ Setup

### 1. **Install dependencies**

```bash
pip install -r requirements.txt
playwright install
```

### 2. **Configure environment variables**

* Set `SLACK_WEBHOOK_URL` (for Slack alerts)
* Edit `gpt_client.py` with your GPT-OSS-120B FastAPI URL

### 3. **Set up persona**

Edit `persona.json` to define your agent's role, style, and goals.

### 4. **(Optional) Prepare tasks**

Add tasks to `tasks.txt` or provide interactively at runtime.

---

## ▶️ Usage

**Run interactively:**

```bash
python commander_ui.py
```

Type instructions or paste tasks; agent will reason and act as needed.

**Or, run in infinite loop mode for 24/7 operation (expandable):**

```python
# Sample code to auto-execute tasks from tasks.txt
from agent import process_instruction
import time
with open('tasks.txt') as f:
    for line in f:
        process_instruction(line.strip())
        time.sleep(5)
```

---

## 🧠 Personas

* Edit `persona.json` for different roles (Bookkeeper, SDR, Dater, etc.)
* You can create and save persona packs for quick swapping.

---

## 🚨 Slack Alerts

* The agent pings you on Slack for any event needing human-in-the-loop, including:

  * 2FA, CAPTCHAs, anti-bot
  * Financial/credential risks
  * Ambiguous or "your choice" moments

---

## ⚙️ Self-Improvement

* Run `self_improve.py` to propose plugin improvements using GPT-OSS-120B.
* Approve, test, and deploy updated plugins.

---

## 🏗️ Extend/Customize

* Add more tools/plugins: Email, Stripe, Social, etc.
* Build a Streamlit dashboard for visual task/agent control.
* Hook in a database for persistent long-term memory.

---

## 💡 Example Tasks

* "Login to Azure portal and list all VMs"
* "Download latest billing report"
* "Reply to any customer emails with a polite response"
* "Send me a Slack if any cost over \$100 appears"
* "Create a new persona for a dating agent and message 5 matches"

---

## 🔐 Security

* Keep secrets out of code; use env variables.
* Review all plugin self-improvements before deployment.
* Monitor Slack for alert events.

---

## 🤝 Contributing

* Fork, branch, and submit pull requests for new plugins, personas, or improvements.

---
