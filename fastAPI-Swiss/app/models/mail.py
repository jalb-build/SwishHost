from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Integer
from sqlalchemy.sql import func
from app.database import Base
import enum


class MailDomainStatus(str, enum.Enum):
    PENDING_DNS = "pending_dns"
    ACTIVE = "active"
    SUSPENDED = "suspended"


class MailDomain(Base):
    __tablename__ = "mail_domains"
    __table_args__ = (
    {'mysql_engine': 'InnoDB', 'mysql_charset': 'utf8mb4'},
)

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    domain = Column(String(255), nullable=False)
    status = Column(Enum(MailDomainStatus), nullable=False, default=MailDomainStatus.PENDING_DNS)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    # __table_args__ = (
    #     {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"},
    #     {"mysql_unique_constraint": "uq_mail_domain_user", "mysql_columns": ["user_id", "domain"]}
    # )


class Mailbox(Base):
    __tablename__ = "mailboxes"
    __table_args__ = (
    {'mysql_engine': 'InnoDB', 'mysql_charset': 'utf8mb4'},
)

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    domain = Column(String(255), nullable=False)
    username = Column(String(120), nullable=False)
    password_hash = Column(String(255), nullable=False)
    quota_mb = Column(Integer, nullable=False, default=2048)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

    # __table_args__ = (
    #     {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"},
    #     {"mysql_unique_constraint": "uq_mailbox", "mysql_columns": ["domain", "username"]}
    # )


class MailboxAlias(Base):
    __tablename__ = "mailbox_aliases"

    id = Column(BigInteger, primary_key=True, index=True)
    mailbox_id = Column(BigInteger, nullable=False, index=True)
    alias = Column(String(255), nullable=False, unique=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
