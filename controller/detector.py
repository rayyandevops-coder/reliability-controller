import time

def classify_failure(service):
    history = service["failure_history"]

    # recent failures in last 30 sec
    recent = [t for t in history if time.time() - t < 30]

    if len(recent) == 1:
        return "transient"
    elif len(recent) >= 3 and len(recent) < 5:
        return "persistent"
    elif len(recent) >= 5:
        return "critical"

    return "transient"