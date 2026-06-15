from pydantic import BaseModel


class InvestigationResult(BaseModel):
    pod_name: str
    namespace: str

    pod_reason: str | None

    logs: str

    events: list

    root_cause: str | None

    confidence: int

    recommendation: str | None