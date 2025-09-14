from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from decimal import Decimal


class BillingPlan(BaseModel):
    id: int
    name: str
    price: Decimal
    currency: str
    features: Optional[List[str]] = None
    created_at: datetime

    class Config:
        from_attributes = True


class Subscription(BaseModel):
    id: int
    plan_id: int
    status: str
    current_period_end: datetime
    created_at: datetime

    class Config:
        from_attributes = True

class SubscriptionCreate(BaseModel):
    plan_id: int
    payment_method_id: str
    current_period_end: datetime


class Invoice(BaseModel):
    id: int
    amount: Decimal
    currency: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class PaymentMethod(BaseModel):
    id: int
    type: str
    brand: Optional[str] = None
    last4: Optional[str] = None
    exp_month: Optional[int] = None
    exp_year: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True


class PaymentMethodCreate(BaseModel):
    type: str
    brand: str
    last4: str
    expMonth: int
    expYear: int


class UsageSummary(BaseModel):
    servers: Dict[str, Any]
    databases: Dict[str, Any]
    hosting: Dict[str, Any]


class RevenueOverview(BaseModel):
    mrr: Decimal
    arr: Decimal
    active_subscriptions: int
    churn_rate: float
