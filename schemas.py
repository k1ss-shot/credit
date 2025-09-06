from pydantic import BaseModel, Field
from typing import Annotated
from enum import Enum

class StatusEnum(str, Enum):
    new = "new"
    approved = "approved"
    rejected = "rejected"

class ApplicationCreate(BaseModel):
    first_name: Annotated[str, Field(max_length=50)]
    last_name: Annotated[str, Field(max_length=100)]
    middle_name: Annotated[str, Field(max_length=30)]
    phone: int = Field(ge=0)
    credit: int = Field(ge=0)
    status: StatusEnum


class ApplicationOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    middle_name: str
    phone: int
    credit: int
    status: StatusEnum

    class Config:
        orm_mode = True
