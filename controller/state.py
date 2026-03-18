import time

services = {
    "service-A": {},
    "service-B": {},
    "service-C": {}
}

def init_services():
    for s in services:
        services[s] = {
            "uptime": 0,
            "failures": 0,
            "recoveries": 0,
            "last_action": "none",
            "last_failure_time": None,
            "cooldown_until": 0,
            "failure_history": [],
            "actions_in_window": []
        }

def get_services():
    return services