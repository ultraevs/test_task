from pydantic import BaseModel

class SourceBase(BaseModel):
    name: str
    code: str


class SourceCreate(SourceBase):
    pass


class SourceRead(SourceBase):
    id: int

    class Config:
        orm_mode = True


class SourceOperatorConfig(BaseModel):
    operator_id: int
    weight: int


class SourceRoutingUpdate(BaseModel):
    operators: list[SourceOperatorConfig]
