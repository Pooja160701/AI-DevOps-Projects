from langgraph.graph import StateGraph, END

from app.graph.state import InvestigationState

from app.graph.nodes import (
    pod_inspector_node,
    logs_collector_node,
    events_analyzer_node,
    deployment_inspector_node,
    network_inspector_node,
    root_cause_node,
    ai_root_cause_node,
)


builder = StateGraph(InvestigationState)

builder.add_node(
    "pod_inspector",
    pod_inspector_node,
)

builder.add_node(
    "logs_collector",
    logs_collector_node,
)

builder.add_node(
    "events_analyzer",
    events_analyzer_node,
)

builder.add_node(
    "root_cause",
    root_cause_node,
)

builder.add_node(
    "deployment_inspector",
    deployment_inspector_node,
)

builder.add_node(
    "network_inspector",
    network_inspector_node,
)

builder.add_node(
    "ai_root_cause",
    ai_root_cause_node,
)

builder.set_entry_point(
    "pod_inspector"
)

builder.add_edge(
    "events_analyzer",
    "deployment_inspector",
)

builder.add_edge(
    "deployment_inspector",
    "network_inspector",
)

builder.add_edge(
    "network_inspector",
    "root_cause",
)

builder.add_edge(
    "root_cause",
    "ai_root_cause",
)

builder.add_edge(
    "ai_root_cause",
    END,
)

builder.add_edge(
    "pod_inspector",
    "logs_collector",
)

builder.add_edge(
    "logs_collector",
    "events_analyzer",
)

graph = builder.compile()

print("\nWORKFLOW LOADED\n")