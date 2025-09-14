from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DomainBase(BaseModel):
    domain_name: str


class DomainCreate(DomainBase):
    registrar: Optional[str] = None


class Domain(DomainBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class DomainRecordBase(BaseModel):
    type: str
    name: str
    value: str
    ttl: int = 3600


class DomainRecordCreate(DomainRecordBase):
    pass


class DomainRecordUpdate(BaseModel):
    value: Optional[str] = None
    ttl: Optional[int] = None


class DomainRecord(DomainRecordBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
