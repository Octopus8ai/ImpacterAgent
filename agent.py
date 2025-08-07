from gpt_client import ask_gpt
from browser_tool import azure_portal_login
from ocr_tool import read_screenshot_text
from cli_tool import run_shell_command
from slack_tool import send_slack_alert
from memory import log_action
from persona import load_persona
def process_instruction(instruction):
    persona = load_persona()
    plan = ask_gpt(f"""
Persona: {persona}
You must accomplish this instruction. If you are stuck (e.g. 2FA, CAPTCHA, sensitive info, or high-risk action) message the human via Slack and pause.
Instruction: {instruction}
If you need to make a choice, always choose 'your choice.'
""")
    print(f"GPT-OSS PLAN: {plan}")
    risky = False
    for word in ["captcha", "2fa", "human review", "payment", "credit card", "unusual"]:
        if word in plan.lower():
            risky = True
    if risky:
        send_slack_alert(f"ImpacterAgent needs help!\\nInstruction: {instruction}\\nPlan: {plan}")
        log_action(instruction, "Slack alert sent", status="HUMAN_NEEDED")
        return
    if "login to Azure portal" in instruction.lower():
        content, screenshot = azure_portal_login("YOUR_EMAIL", "YOUR_PASSWORD")
        ocr_text = read_screenshot_text(screenshot)
        log_action(instruction, ocr_text)
        print(ocr_text)
    elif "run" in instruction.lower() and "az" in instruction.lower():
        result = run_shell_command(instruction)
        log_action(instruction, result)
        print(result)
    else:
        answer = ask_gpt(instruction)
        log_action(instruction, answer)
        print(answer)
