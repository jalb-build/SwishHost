from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class VoIPAccountBase(BaseModel):
    username: str
    plan: str


class VoIPAccountCreate(VoIPAccountBase):
    pass


class VoIPAccount(VoIPAccountBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class OrderNumbersRequest(BaseModel):
    country: str
    quantity: int


class PBXExtension(BaseModel):
    extension: str
    target: str


class CallRoutingRule(BaseModel):
    when: str
    action: str
    to: Optional[str] = None


class CallRoutingRules(BaseModel):
    account_id: str
    rules: List[CallRoutingRule]
