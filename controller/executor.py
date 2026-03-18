import time

def execute(service, action):
    if action == "wait":
        service["last_action"] = "wait"

    elif action == "restart":
        service["recoveries"] += 1
        service["last_action"] = "restart"

    elif action == "escalate":
        service["last_action"] = "critical"

    service["cooldown_until"] = time.time() + 20
    service["actions_in_window"].append(time.time())