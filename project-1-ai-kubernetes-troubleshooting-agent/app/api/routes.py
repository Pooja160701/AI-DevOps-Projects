from fastapi import APIRouter
from app.graph.workflow import graph
from app.database.crud import (
    save_investigation,
    get_all_investigations,
    get_investigation_by_id,
)

router = APIRouter()


@router.get("/health")
def health():

    return {
        "status": "healthy"
    }


@router.post("/investigate")
def investigate():

    result = graph.invoke({})

    save_investigation(
        pod_name=result["pod_name"],
        root_cause=result["root_cause"],
        confidence=result["confidence"],
        recommendation=result["recommendation"],
        prevention=result["prevention"],
    )

    return {
        "pod_name": result["pod_name"],
        "root_cause": result["root_cause"],
        "confidence": result["confidence"],
        "recommendation": result["recommendation"],
        "prevention": result["prevention"],
    }

@router.get("/history")
def history():

    investigations = get_all_investigations()

    return [
        {
            "id": row.id,
            "pod_name": row.pod_name,
            "root_cause": row.root_cause,
            "confidence": row.confidence,
        }
        for row in investigations
    ]


@router.get("/history/{investigation_id}")
def history_detail(
    investigation_id: int
):

    row = get_investigation_by_id(
        investigation_id
    )

    if not row:

        return {
            "error": "Investigation not found"
        }

    return {
        "id": row.id,
        "pod_name": row.pod_name,
        "root_cause": row.root_cause,
        "confidence": row.confidence,
        "recommendation": row.recommendation,
        "prevention": row.prevention,
    }