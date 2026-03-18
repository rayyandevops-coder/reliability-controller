import time

COOLDOWN = 20
MAX_ACTIONS = 3
WINDOW = 60

def in_cooldown(service):
    return time.time() < service["cooldown_until"]

def rate_limited(service):
    now = time.time()
    service["actions_in_window"] = [
        t for t in service["actions_in_window"] if now - t < WINDOW
    ]
    return len(service["actions_in_window"]) >= MAX_ACTIONS

def decide(service, failure_type):
    
    if in_cooldown(service):
        return "no_action", "in cooldown"

    if rate_limited(service):
        return "no_action", "rate limited"

    if failure_type == "transient":
        return "wait", "temporary spike"

    elif failure_type == "persistent":
         if service["failures"] >= 3 and not in_cooldown(service):
             return "restart", "repeated failures threshold reached"

    elif failure_type == "critical":
         if service["failures"] >= 5:
             return "escalate", "system unstable critical"
         return "restart", "attempt recovery before escalation"

    return "wait", "default"