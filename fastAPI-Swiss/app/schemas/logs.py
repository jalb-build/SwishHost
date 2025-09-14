from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LogEntry(BaseModel):
    id: int
    type: str
    message: str
    actor_id: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True


class SupportTicket(BaseModel):
    id: int
    subject: str
    status: str
    priority: str
    created_at: datetime

    class Config:
        from_attributes = True
