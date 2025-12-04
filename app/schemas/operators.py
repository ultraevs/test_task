from pydantic import BaseModel

class OperatorBase(BaseModel):
    name: str
    is_active: bool = True
    max_active_load: int = 10


class OperatorCreate(OperatorBase):
    pass


class OperatorUpdate(BaseModel):
    name: str | None = None
    is_active: bool | None = None
    max_active_load: int | None = None


class OperatorRead(OperatorBase):
    id: int

    class Config:
        orm_mode = True
