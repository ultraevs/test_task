from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db.models import Lead

router = APIRouter()


@router.get("/")
def list_leads(db: Session = Depends(get_db)):
    leads = db.query(Lead).all()
    return [
        {
            "id": lead.id,
            "external_id": lead.external_id,
            "name": lead.name,
            "contacts_count": len(lead.contacts),
        }
        for lead in leads
    ]


@router.get("/{lead_id}")
def get_lead_detail(lead_id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).get(lead_id)
    if not lead:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Lead not found")

    return {
        "id": lead.id,
        "external_id": lead.external_id,
        "name": lead.name,
        "contacts": [
            {
                "id": c.id,
                "source_id": c.source_id,
                "operator_id": c.operator_id,
                "status": c.status,
                "created_at": c.created_at,
            }
            for c in lead.contacts
        ],
    }
