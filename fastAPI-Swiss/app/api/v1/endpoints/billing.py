from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.billing import BillingPlan, Subscription, SubscriptionStatus, Invoice, PaymentMethod, UsageSummary
from app.models.user import User
from app.schemas.billing import BillingPlan as BillingPlanSchema, Subscription as SubscriptionSchema, Invoice as InvoiceSchema, PaymentMethod as PaymentMethodSchema, PaymentMethodCreate, UsageSummary as UsageSummarySchema, SubscriptionCreate as SubscriptionCreate
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.get("/plans", response_model=List[BillingPlanSchema])
def get_billing_plans(db: Session = Depends(get_db)):
    """List available billing plans."""
    plans = db.query(BillingPlan).all()
    return plans


@router.post("/subscribe", response_model=SubscriptionSchema, status_code=status.HTTP_201_CREATED)
def subscribe_to_plan(
    subscription_data: SubscriptionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Subscribe to a service/plan."""
    # This is a placeholder implementation
    # In a real app, you'd integrate with payment processors like Stripe
    subscription = Subscription(
        user_id=current_user.id,
        plan_id=subscription_data.plan_id,
        status='ACTIVE',  # Must match ENUM exactly
        current_period_end=subscription_data.current_period_end
    )
    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    
    return subscription


@router.get("/invoices", response_model=List[InvoiceSchema])
def get_invoices(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get customer invoices (paginated)."""
    offset = (page - 1) * page_size
    invoices = db.query(Invoice).filter(Invoice.user_id == current_user.id).offset(offset).limit(page_size).all()
    return invoices


@router.get("/payment-methods", response_model=List[PaymentMethodSchema])
def get_payment_methods(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List payment methods."""
    payment_methods = db.query(PaymentMethod).filter(PaymentMethod.user_id == current_user.id).all()
    return payment_methods


@router.post("/payment-methods", response_model=PaymentMethodSchema, status_code=status.HTTP_201_CREATED)
def add_payment_method(
    payment_method_data: PaymentMethodCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Add/update payment method."""
    # This is a placeholder implementation
    # In a real app, you'd integrate with payment processors
    payment_method = PaymentMethod(
        user_id=current_user.id,
        type=payment_method_data.type,
        brand=payment_method_data.brand,
        last4=payment_method_data.last4,
        exp_month=payment_method_data.expMonth,
        exp_year=payment_method_data.expYear
    )
    db.add(payment_method)
    db.commit()
    db.refresh(payment_method)
    
    return payment_method


@router.get("/usage", response_model=UsageSummarySchema)
def get_usage_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get resource usage summary per service."""
    # This is a placeholder implementation
    return UsageSummarySchema(
        servers={"hours": 123.5, "bandwidthGB": 250},
        databases={"storageGB": 30, "backups": 12},
        hosting={"requests": 150000, "transferGB": 55.2}
    )
