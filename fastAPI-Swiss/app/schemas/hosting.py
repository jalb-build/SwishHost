from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class HostingSiteBase(BaseModel):
    domain: str
    plan: str


class HostingSiteCreate(HostingSiteBase):
    pass


class HostingSite(HostingSiteBase):
    id: int
    ftp_user: Optional[str] = None
    sftp_host: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
