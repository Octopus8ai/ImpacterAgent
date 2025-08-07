import datetime
LOG_FILE = "agent_log.txt"
def log_action(action, result, status="OK"):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.datetime.now()} | {action} | {status} | {result}\\n")
def recall_last(n=10):
    with open(LOG_FILE, "r") as f:
        lines = f.readlines()
    return lines[-n:]
