from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.infrastructure import Server
from app.models.billing import BillingPlan, Subscription
from app.models.logs import SupportTicket
from app.schemas.user import User as UserSchema
from app.schemas.infrastructure import Server as ServerSchema
from app.schemas.billing import RevenueOverview
from app.schemas.logs import SupportTicket as SupportTicketSchema
from app.api.deps import get_current_active_user
from typing import List
from decimal import Decimal

router = APIRouter()


@router.get("/users", response_model=List[UserSchema])
def get_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all users (admin only)."""
    # This is a placeholder - implement proper admin role checking
    users = db.query(User).all()
    return users


@router.get("/servers", response_model=List[ServerSchema])
def get_all_servers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """See all customers' infrastructure (admin only)."""
    # This is a placeholder - implement proper admin role checking
    servers = db.query(Server).all()
    return servers


@router.get("/billing", response_model=RevenueOverview)
def get_revenue_overview(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Revenue overview (admin only)."""
    # This is a placeholder - implement proper admin role checking and calculations
    return RevenueOverview(
        mrr=Decimal("12500.75"),
        arr=Decimal("150009.0"),
        active_subscriptions=842,
        churn_rate=0.023
    )


@router.get("/support/tickets", response_model=List[SupportTicketSchema])
def get_support_tickets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Support tickets (admin only)."""
    # This is a placeholder - implement proper admin role checking
    tickets = db.query(SupportTicket).all()
    return tickets
