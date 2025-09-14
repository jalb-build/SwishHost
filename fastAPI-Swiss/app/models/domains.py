from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Integer
from sqlalchemy.sql import func
from app.database import Base
import enum


class DomainStatus(str, enum.Enum):
    ACTIVE = "active"
    PENDING = "pending"
    SUSPENDED = "suspended"


class Domain(Base):
    __tablename__ = "domains"
    __table_args__ = {'mysql_engine': 'InnoDB', 'mysql_charset': 'utf8mb4'}

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    domain_name = Column(String(255), nullable=False)
    registrar = Column(String(80), nullable=True)
    status = Column(Enum(DomainStatus), nullable=False, default=DomainStatus.PENDING)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    # __table_args__ = (
    #     {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"},
    #     {"mysql_unique_constraint": "uq_domain_user", "mysql_columns": ["user_id", "domain_name"]}
    # )


class RecordType(str, enum.Enum):
    A = "A"
    AAAA = "AAAA"
    CNAME = "CNAME"
    MX = "MX"
    TXT = "TXT"


class DomainRecord(Base):
    __tablename__ = "domain_records"

    id = Column(BigInteger, primary_key=True, index=True)
    domain_id = Column(BigInteger, nullable=False, index=True)
    type = Column(Enum(RecordType), nullable=False)
    name = Column(String(255), nullable=False)
    value = Column(String(1024), nullable=False)
    ttl = Column(Integer, nullable=False, default=3600)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
