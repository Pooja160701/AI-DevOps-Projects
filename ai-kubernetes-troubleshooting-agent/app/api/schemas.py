from pydantic import BaseModel


class InvestigationResponse(BaseModel):

    pod_name: str

    root_cause: str

    confidence: int

    recommendation: str

    prevention: str