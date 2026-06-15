from typing import TypedDict


class InvestigationState(TypedDict):

    pod_name: str
    namespace: str

    pod_reason: str

    logs: str

    events: list

    deployments: list

    services: list

    root_cause: str

    confidence: int

    recommendation: str

    ai_analysis: str

    prevention: str