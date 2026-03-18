def calculate_stability(services):
    total_failures = sum(s["failures"] for s in services.values())
    total_recoveries = sum(s["recoveries"] for s in services.values())

    score = 100 - (total_failures * 2) + (total_recoveries * 3)
    return max(0, min(100, score))


def build_metrics(services):
    return {
        "total_services": len(services),
        "services": services,
        "system_stability_score": calculate_stability(services)
    }