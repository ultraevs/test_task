from sqlalchemy.orm import Session
from app.db.models import Lead

def get_or_create_lead(db: Session, external_id: str, name: str | None = None) -> Lead:
    lead = db.query(Lead).filter(Lead.external_id == external_id).first()
    if lead:
        return lead
    lead = Lead(external_id=external_id, name=name)
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead
