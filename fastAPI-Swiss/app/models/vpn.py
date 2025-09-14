from sqlalchemy import Column, BigInteger, String, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum


class VPNPlan(str, enum.Enum):
    STANDARD = "standard"
    PREMIUM = "premium"


class VPNStatus(str, enum.Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"


class VPNAccount(Base):
    __tablename__ = "vpn_accounts"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    username = Column(String(120), nullable=False, unique=True)
    plan = Column(Enum(VPNPlan), nullable=False)
    status = Column(Enum(VPNStatus), nullable=False, default=VPNStatus.ACTIVE)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
