from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ServerBase(BaseModel):
    region: str
    os: str
    size: str


class ServerCreate(ServerBase):
    ssh_keys: Optional[List[str]] = None


class ServerResize(BaseModel):
    size: str


class Server(ServerBase):
    id: int
    status: str
    ip: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class DatabaseBase(BaseModel):
    db_type: str
    name: str


class DatabaseCreate(DatabaseBase):
    region: Optional[str] = None
    size: str = "medium"


class DatabaseUpdate(BaseModel):
    size: Optional[str] = None
    backup: Optional[bool] = None


class Database(DatabaseBase):
    id: int
    status: str
    connection_uri: Optional[str] = None
    region: Optional[str] = None
    size: str
    created_at: datetime

    class Config:
        from_attributes = True


class DatabaseBackup(BaseModel):
    id: int
    created_at: datetime
    size_gb: float

    class Config:
        from_attributes = True
