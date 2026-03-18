import json
from datetime import datetime

def log(service_name, event, ftype, decision, reason):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "service": service_name,
        "event": event,
        "type": ftype,
        "decision": decision,
        "reason": reason
    }
    print(json.dumps(entry))