from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class MailboxBase(BaseModel):
    username: str
    domain: str


class MailboxCreate(MailboxBase):
    password: str


class MailboxUpdate(BaseModel):
    password: Optional[str] = None
    quota: Optional[int] = None
    aliases: Optional[List[str]] = None


class Mailbox(MailboxBase):
    id: int
    quota_mb: int
    aliases: List[str] = []
    created_at: datetime

    class Config:
        from_attributes = True
