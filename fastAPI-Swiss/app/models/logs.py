from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Text
from sqlalchemy.sql import func
from app.database import Base
import enum


class LogType(str, enum.Enum):
    SECURITY = "security"
    BILLING = "billing"
    API = "api"
    SYSTEM = "system"


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=True, index=True)
    type = Column(Enum(LogType), nullable=False)
    message = Column(Text, nullable=False)
    actor_id = Column(BigInteger, nullable=True, index=True)
    created_at = Column(DateTime, nullable=False)


class TicketStatus(str, enum.Enum):
    OPEN = "open"
    PENDING = "pending"
    RESOLVED = "resolved"
    CLOSED = "closed"


class TicketPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class SupportTicket(Base):
    __tablename__ = "support_tickets"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    subject = Column(String(200), nullable=False)
    status = Column(Enum(TicketStatus), nullable=False, default=TicketStatus.OPEN)
    priority = Column(Enum(TicketPriority), nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
