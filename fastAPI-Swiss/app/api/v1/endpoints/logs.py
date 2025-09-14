from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.logs import ActivityLog, SupportTicket
from app.models.user import User
from app.schemas.logs import LogEntry, SupportTicket as SupportTicketSchema
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.get("/activity", response_model=List[LogEntry])
def get_activity_logs(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get API & control panel actions."""
    offset = (page - 1) * page_size
    logs = db.query(ActivityLog).filter(
        ActivityLog.user_id == current_user.id
    ).offset(offset).limit(page_size).all()
    
    return logs


@router.get("/billing", response_model=List[LogEntry])
def get_billing_logs(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get billing-related logs."""
    offset = (page - 1) * page_size
    logs = db.query(ActivityLog).filter(
        ActivityLog.user_id == current_user.id,
        ActivityLog.type == "billing"
    ).offset(offset).limit(page_size).all()
    
    return logs


@router.get("/security", response_model=List[LogEntry])
def get_security_logs(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get login attempts, 2FA events."""
    offset = (page - 1) * page_size
    logs = db.query(ActivityLog).filter(
        ActivityLog.user_id == current_user.id,
        ActivityLog.type == "security"
    ).offset(offset).limit(page_size).all()
    
    return logs
