import time

LOG_FILE = "audit_log.txt"


def log_event(user, action):

    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    line = f"[{timestamp}] USER={user} ACTION={action}\n"

    with open(LOG_FILE, "a") as f:
        f.write(line)