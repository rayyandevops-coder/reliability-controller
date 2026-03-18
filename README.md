Distributed Reliability Controller

Overview:
This system extends a monitoring service into a Distributed Reliability Controller that:
Monitors multiple services independently
Detects and classifies failures
Applies controlled recovery decisions
Prevents overreaction using cooldown and rate limiting
Provides observability via metrics and structured logs

Architecture:
Monitor → Detect → Decide → Act → Metrics
Monitoring Layer → Simulates service health
Failure Detector → Classifies failures
Decision Engine → Controls actions (core logic)
Executor → Performs recovery
Metrics + Logs → Observability

Multi-Service Design:
Each service is independent:
service-A
service-B
service-C

Each tracks:
failures
recoveries
last_action
cooldown
failure history

Failure Classification
Failures are classified based on frequency:
Type	    Condition
Transient	Single failure
Persistent	3+ failures in short time
Critical	5+ failures

Decision Strategy (CORE)
System follows:
Detection → Decision → Action
Rules:
If in cooldown → NO ACTION
If rate limited → NO ACTION
Transient → WAIT
Persistent → RESTART
Critical → ESCALATE
Prevents unnecessary recovery actions

Cooldown + Rate Limiting
Cooldown per service: 20 seconds
Max actions per minute: 3
Prevents restart storms

Recovery Strategies
Level	   Action
Level 1	   Wait (no restart)
Level 2	   Restart
Level 3	   Escalate

Observability
/metrics endpoint returns:
total_services
failure_count per service
recovery_count per service
last_action
system_stability_score

Stability Score
Score = 100 - (failures × 2) + (recoveries × 3)
Range: 0 – 100

Logging Format
Example:
{
  "timestamp": "2026-03-18T12:00:00",
  "service": "service-A",
  "event": "failure_detected",
  "type": "persistent",
  "decision": "restart",
  "reason": "repeated failures"
}

Run with Docker:
docker build -t reliability-controller .
docker run -p 5000:5000 reliability-controller

Kubernetes Deployment:
kubectl apply -f k8s/
kubectl get pods
kubectl logs <pod-name>


The system is designed to prioritize stability over reaction, ensuring controlled recovery under repeated failure conditions.
I designed a distributed reliability controller that prioritizes controlled recovery instead of immediate action. It uses a decision layer with failure classification, cooldown, and rate limiting to prevent cascading failures and ensure system stability under repeated stress.
The system prioritizes controlled recovery over aggressive intervention,ensuring stability under repeated failure conditions.