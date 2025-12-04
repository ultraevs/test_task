from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db.models import Operator
from app.schemas.operators import OperatorCreate, OperatorRead, OperatorUpdate

router = APIRouter()


@router.post("/", response_model=OperatorRead)
def create_operator(data: OperatorCreate, db: Session = Depends(get_db)):
    op = Operator(
        name=data.name,
        is_active=data.is_active,
        max_active_load=data.max_active_load,
    )
    db.add(op)
    db.commit()
    db.refresh(op)
    return op


@router.get("/", response_model=list[OperatorRead])
def list_operators(db: Session = Depends(get_db)):
    return db.query(Operator).all()


@router.patch("/{operator_id}", response_model=OperatorRead)
def update_operator(operator_id: int, data: OperatorUpdate, db: Session = Depends(get_db)):
    op = db.query(Operator).get(operator_id)
    if not op:
        raise HTTPException(status_code=404, detail="Operator not found")

    if data.name is not None:
        op.name = data.name
    if data.is_active is not None:
        op.is_active = data.is_active
    if data.max_active_load is not None:
        op.max_active_load = data.max_active_load

    db.commit()
    db.refresh(op)
    return op
