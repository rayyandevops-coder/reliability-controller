from flask import Flask, jsonify
import random
import time

from controller.state import init_services, get_services
from controller.detector import classify_failure
from controller.decision import decide
from controller.executor import execute
from utils.logger import log
from utils.metrics import build_metrics

app = Flask(__name__)

init_services()

@app.route("/")
def home():
    return "Reliability Controller Running"

@app.route("/simulate")
def simulate():
    services = get_services()

    for name, service in services.items():

        # simulate failure randomly
        if random.randint(1, 3) == 1:
            service["failures"] += 1
            service["failure_history"].append(time.time())

            ftype = classify_failure(service)
            action, reason = decide(service, ftype)

            if action != "no_action":
                execute(service, action)

            log(name, "failure_detected", ftype, action, reason)

    return "Simulation executed"

@app.route("/metrics")
def metrics():
    return jsonify(build_metrics(get_services()))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)