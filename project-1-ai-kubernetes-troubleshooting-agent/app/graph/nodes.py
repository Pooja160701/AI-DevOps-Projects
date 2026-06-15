from app.collectors.pod_inspector import get_pods
from app.collectors.logs_collector import get_logs
from app.collectors.events_analyzer import get_events
from app.collectors.deployment_inspector import get_deployments
from app.services.root_cause_engine import analyze
from app.agents.root_cause_agent import analyze_with_ai
from app.services.json_parser import parse_ai_response

from app.collectors.network_inspector import (
    get_services,
    get_endpoints,
)

def pod_inspector_node(state):

    print("RUNNING: pod_inspector")

    pods = get_pods()

    target = None

    failure_reasons = [
        "CrashLoopBackOff",
        "ImagePullBackOff",
        "ErrImagePull",
        "OOMKilled",
        "Pending",
        "Error",
    ]

    for pod in pods:

        reason = pod.get("reason")

        if reason in failure_reasons:

            target = pod

            break

    if target is None:

        for pod in pods:

            if pod["namespace"] == "default":

                target = pod

                break

    state["pod_name"] = target["name"]

    state["namespace"] = target["namespace"]

    state["pod_reason"] = target.get("reason")

    return state


def logs_collector_node(state):
    print("RUNNING: logs_collector")
    logs = get_logs(state["pod_name"])

    if isinstance(logs, bytes):
        logs = logs.decode("utf-8")

    state["logs"] = logs

    return state


def events_analyzer_node(state):
    print("RUNNING: events_analyzer")
    state["events"] = get_events()
    return state


def root_cause_node(state):

    print("RUNNING: root_cause")

    result = analyze(
        pod_reason=state["pod_reason"],
        logs=state["logs"],
        events=state["events"],
        endpoints=state.get("endpoints", []),
    )

    state["root_cause"] = result["root_cause"]

    state["confidence"] = result["confidence"]

    state["recommendation"] = result["recommendation"]

    return state


def deployment_inspector_node(state):
    print("RUNNING: deployment_inspector")
    state["deployments"] = get_deployments()
    return state


def network_inspector_node(state):
    print("RUNNING: network_inspector")
    state["services"] = get_services()
    state["endpoints"] = get_endpoints()
    return state


def ai_root_cause_node(state):

    print("RUNNING: ai_root_cause")

    ai_result = analyze_with_ai(
        state["pod_reason"],
        state["logs"],
        state["events"],
        state["deployments"],
        state["services"],
    )

    state["ai_analysis"] = ai_result

    parsed = parse_ai_response(ai_result)

    confidence = parsed.get("confidence", 0)

    if isinstance(confidence, float):
        confidence = int(confidence * 100)

    state["root_cause"] = parsed.get(
        "root_cause",
        state.get("root_cause"),
    )

    state["confidence"] = confidence

    state["recommendation"] = parsed.get(
        "recommendation",
        state.get("recommendation"),
    )

    state["prevention"] = parsed.get(
        "prevention",
        "No prevention provided",
    )

    return state


def endpoint_inspector_node(state):

    print("RUNNING: endpoint_inspector")

    state["endpoints"] = get_endpoints()

    return state