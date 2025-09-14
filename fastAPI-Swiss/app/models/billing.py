from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Numeric, JSON, Integer
from sqlalchemy.sql import func
from app.database import Base
import enum


class BillingPlan(Base):
    __tablename__ = "billing_plans"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    currency = Column(String(3), nullable=False)
    features = Column(JSON, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class PaymentMethodType(str, enum.Enum):
    CARD = "card"
    IBAN = "iban"


class PaymentMethod(Base):
    __tablename__ = "payment_methods"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    type = Column(Enum(PaymentMethodType), nullable=False)
    brand = Column(String(50), nullable=True)
    last4 = Column(String(4), nullable=True)
    exp_month = Column(Integer, nullable=True)
    exp_year = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class SubscriptionStatus(str, enum.Enum):
    ACTIVE = "active"
    PAST_DUE = "past_due"
    CANCELED = "canceled"


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    plan_id = Column(BigInteger, nullable=False, index=True)
    status = Column(Enum(SubscriptionStatus), nullable=False)
    current_period_end = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class InvoiceStatus(str, enum.Enum):
    PAID = "paid"
    UNPAID = "unpaid"
    PENDING = "pending"


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    amount = Column(Numeric(12, 2), nullable=False)
    currency = Column(String(3), nullable=False)
    status = Column(Enum(InvoiceStatus), nullable=False)
    created_at = Column(DateTime, nullable=False)


class UsageSummary(Base):
    __tablename__ = "usage_summary"

    __table_args__ = (
        {'mysql_engine': 'InnoDB', 'mysql_charset': 'utf8mb4'},
    )

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    period_start = Column(DateTime, nullable=False)
    period_end = Column(DateTime, nullable=False)
    servers_hours = Column(Numeric(12, 2), nullable=False, default=0)
    servers_bandwidth_gb = Column(Numeric(12, 2), nullable=False, default=0)
    db_storage_gb = Column(Numeric(12, 2), nullable=False, default=0)
    db_backups = Column(Integer, nullable=False, default=0)
    hosting_requests = Column(BigInteger, nullable=False, default=0)
    hosting_transfer_gb = Column(Numeric(12, 2), nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    # __table_args__ = (
    #     {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"},
    #     {"mysql_unique_constraint": "uq_usage_user_period", "mysql_columns": ["user_id", "period_start", "period_end"]}
    # )
