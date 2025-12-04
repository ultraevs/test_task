from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.deps import get_db
from app.db.models import Contact, Operator, Source

router = APIRouter()


@router.get("/distribution")
def get_distribution(db: Session = Depends(get_db)):
    rows = (
        db.query(
            Operator.name.label("operator"),
            Source.code.label("source"),
            func.count(Contact.id).label("count"),
        )
        .join(Contact, Contact.operator_id == Operator.id)
        .join(Source, Source.id == Contact.source_id)
        .group_by(Operator.name, Source.code)
        .all()
    )
    return [
        {"operator": r.operator, "source": r.source, "count": r.count}
        for r in rows
    ]
