# app/api/routes/contacts.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db.models import Contact
from app.schemas.contacts import ContactCreate, ContactWithOperator
from app.services.leads import get_or_create_lead
from app.services.assig import get_source_by_code, choose_operator_for_source

router = APIRouter()


@router.post("/", response_model=ContactWithOperator)
def create_contact(
    data: ContactCreate,
    db: Session = Depends(get_db),
):
    lead = get_or_create_lead(db, external_id=data.lead_external_id, name=data.lead_name)

    source = get_source_by_code(db, data.source_code)
    if not source:
        raise HTTPException(status_code=400, detail="Source not found")

    operator = choose_operator_for_source(db, source)

    contact = Contact(
        lead_id=lead.id,
        source_id=source.id,
        operator_id=operator.id if operator else None,
        status="open",
        payload=data.payload,
    )
    db.add(contact)
    db.commit()
    db.refresh(contact)

    return ContactWithOperator(
        id=contact.id,
        lead_id=contact.lead_id,
        source_id=contact.source_id,
        operator_id=contact.operator_id,
        status=contact.status,
        created_at=contact.created_at,
        payload=contact.payload,
        operator_name=operator.name if operator else None,
    )
