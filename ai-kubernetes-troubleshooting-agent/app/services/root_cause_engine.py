def detect_service_mismatch(endpoints):

    for ep in endpoints:

        if ep["has_endpoints"] is False:

            return True

    return False


def analyze(
    pod_reason,
    logs,
    events,
    endpoints=None,
):

    logs = str(logs).lower()

    events_text = str(events).lower()

    pod_reason = str(pod_reason).lower()

    endpoints = endpoints or []

    # DATABASE_URL Missing

    if "database_url" in logs:

        return {
            "root_cause":
                "Missing DATABASE_URL environment variable",

            "confidence": 98,

            "recommendation":
                "Add DATABASE_URL via ConfigMap or Secret"
        }

    # OOMKilled

    if (
        "oomkilled" in events_text
        or "oomkilled" in pod_reason
    ):

        return {
            "root_cause":
                "Container OOMKilled",

            "confidence": 95,

            "recommendation":
                "Increase memory requests and limits"
        }

    # Image Pull Failure

    if (
        "imagepullbackoff" in events_text
        or "errimagepull" in events_text
        or "imagepullbackoff" in pod_reason
    ):

        return {
            "root_cause":
                "Invalid container image",

            "confidence": 96,

            "recommendation":
                "Verify image name, tag and registry access"
        }

    # Pending

    if "pending" in pod_reason:

        return {
            "root_cause":
                "Pod cannot be scheduled",

            "confidence": 97,

            "recommendation":
                "Review node resources and scheduling constraints"
        }

    # DNS Failure

    if (
        "nxdomain" in logs
        or "can't find" in logs
        or "server can't find" in logs
    ):

        return {
            "root_cause":
                "DNS resolution failure",

            "confidence": 95,

            "recommendation":
                "Verify Service DNS name and CoreDNS health"
        }

    # Readiness Probe Failure

    if "readiness probe failed" in events_text:

        return {
            "root_cause":
                "Readiness probe misconfigured",

            "confidence": 97,

            "recommendation":
                "Verify readiness probe path and port"
        }

    # Rollout Failure

    if (
        "progress deadline exceeded" in events_text
        or "rollout" in events_text
    ):

        return {
            "root_cause":
                "Deployment rollout failure",

            "confidence": 97,

            "recommendation":
                "Investigate unavailable replicas and deployment events"
        }

    # Service Selector Mismatch

    if detect_service_mismatch(endpoints):

        return {
            "root_cause":
                "Service selector mismatch",

            "confidence": 96,

            "recommendation":
                "Verify Service selectors match Pod labels"
        }

    return {
        "root_cause":
            "Unknown",

        "confidence": 20,

        "recommendation":
            "Manual investigation required"
    }