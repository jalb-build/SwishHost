from sqlalchemy import Column, BigInteger, String, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum


class VoIPPlan(str, enum.Enum):
    STARTER = "starter"
    BUSINESS = "business"
    ENTERPRISE = "enterprise"


class VoIPStatus(str, enum.Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"


class VoIPAccount(Base):
    __tablename__ = "voip_accounts"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    username = Column(String(40), nullable=False, unique=True)
    plan = Column(Enum(VoIPPlan), nullable=False)
    status = Column(Enum(VoIPStatus), nullable=False, default=VoIPStatus.ACTIVE)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class VoIPExtension(Base):
    __tablename__ = "voip_extensions"
    __table_args__ = (
    {'mysql_engine': 'InnoDB', 'mysql_charset': 'utf8mb4'},
)

    id = Column(BigInteger, primary_key=True, index=True)
    account_id = Column(BigInteger, nullable=False, index=True)
    extension = Column(String(20), nullable=False)
    target = Column(String(50), nullable=False)

    # __table_args__ = (
    #     {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"},
    #     {"mysql_unique_constraint": "uq_voip_ext", "mysql_columns": ["account_id", "extension"]}
    # )


class VoIPNumber(Base):
    __tablename__ = "voip_numbers"

    id = Column(BigInteger, primary_key=True, index=True)
    account_id = Column(BigInteger, nullable=False, index=True)
    e164_number = Column(String(30), nullable=False, unique=True)
    assigned_at = Column(DateTime, nullable=False, server_default=func.now())


class VoIPCallRouting(Base):
    __tablename__ = "voip_call_routing"

    id = Column(BigInteger, primary_key=True, index=True)
    account_id = Column(BigInteger, nullable=False, index=True)
    rule_when = Column(String(50), nullable=False)
    action = Column(String(50), nullable=False)
    action_to = Column(String(64), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
