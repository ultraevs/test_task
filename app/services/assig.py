import random
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.models import Source, SourceOperator, Operator, Contact

def get_source_by_code(db: Session, code: str) -> Source | None:
    return db.query(Source).filter(Source.code == code).first()


def get_active_load(db: Session, operator_id: int) -> int:
    return (
        db.query(func.count(Contact.id))
        .filter(
            Contact.operator_id == operator_id,
            Contact.status == "open",
        )
        .scalar()
    )


def choose_operator_for_source(db: Session, source: Source) -> Operator | None:
    source_ops = (
        db.query(SourceOperator)
        .join(Operator)
        .filter(
            SourceOperator.source_id == source.id,
            Operator.is_active == True,  # noqa
        )
        .all()
    )

    eligible: list[tuple[Operator, int]] = []

    for so in source_ops:
        op = so.operator
        current_load = get_active_load(db, op.id)
        if current_load < op.max_active_load:
            eligible.append((op, so.weight))

    if not eligible:
        return None

    total_weight = sum(weight for _, weight in eligible)
    r = random.uniform(0, total_weight)
    cum = 0.0
    for op, weight in eligible:
        cum += weight
        if r <= cum:
            return op

    return eligible[-1][0]
