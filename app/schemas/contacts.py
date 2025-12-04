from pydantic import BaseModel
from typing import Any
from datetime import datetime

class ContactCreate(BaseModel):
    lead_external_id: str
    lead_name: str | None = None
    source_code: str
    payload: dict[str, Any] | None = None


class ContactRead(BaseModel):
    id: int
    lead_id: int
    source_id: int
    operator_id: int | None
    status: str
    created_at: datetime
    payload: dict[str, Any] | None = None

    class Config:
        orm_mode = True


class ContactWithOperator(ContactRead):
    operator_name: str | None = None
