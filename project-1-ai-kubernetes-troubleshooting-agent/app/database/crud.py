from app.database.database import SessionLocal
from app.database.models import Investigation


def save_investigation(
    pod_name,
    root_cause,
    confidence,
    recommendation,
    prevention,
):

    db = SessionLocal()

    try:

        investigation = Investigation(
            pod_name=pod_name,
            root_cause=root_cause,
            confidence=confidence,
            recommendation=recommendation,
            prevention=prevention,
        )

        db.add(investigation)

        db.commit()

        db.refresh(investigation)

        return investigation

    finally:

        db.close()

def get_all_investigations():

    db = SessionLocal()

    try:

        return db.query(
            Investigation
        ).order_by(
            Investigation.id.desc()
        ).all()

    finally:

        db.close()


def get_investigation_by_id(
    investigation_id,
):

    db = SessionLocal()

    try:

        return db.query(
            Investigation
        ).filter(
            Investigation.id == investigation_id
        ).first()

    finally:

        db.close()