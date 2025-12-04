from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db.models import Source, SourceOperator, Operator
from app.schemas.sources import SourceCreate, SourceRead, SourceRoutingUpdate

router = APIRouter()


@router.post("/", response_model=SourceRead)
def create_source(data: SourceCreate, db: Session = Depends(get_db)):
    src = Source(name=data.name, code=data.code)
    db.add(src)
    db.commit()
    db.refresh(src)
    return src


@router.get("/", response_model=list[SourceRead])
def list_sources(db: Session = Depends(get_db)):
    return db.query(Source).all()


@router.put("/{source_id}/routing", response_model=SourceRead)
def update_source_routing(
    source_id: int,
    cfg: SourceRoutingUpdate,
    db: Session = Depends(get_db),
):
    source = db.query(Source).get(source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")

    db.query(SourceOperator).filter(SourceOperator.source_id == source_id).delete()
    db.commit()

    for op_cfg in cfg.operators:
        op = db.query(Operator).get(op_cfg.operator_id)
        if not op:
            raise HTTPException(
                status_code=400,
                detail=f"Operator {op_cfg.operator_id} not found",
            )
        so = SourceOperator(
            source_id=source_id,
            operator_id=op_cfg.operator_id,
            weight=op_cfg.weight,
        )
        db.add(so)

    db.commit()
    db.refresh(source)
    return source
