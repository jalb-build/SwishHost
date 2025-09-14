from pydantic import BaseModel
from datetime import datetime


class VPNAccountBase(BaseModel):
    username: str
    plan: str


class VPNAccountCreate(VPNAccountBase):
    pass


class VPNAccount(VPNAccountBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
