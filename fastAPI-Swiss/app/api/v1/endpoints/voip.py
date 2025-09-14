from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.voip import VoIPAccount, VoIPExtension, VoIPNumber, VoIPCallRouting
from app.models.user import User
from app.schemas.voip import VoIPAccount as VoIPAccountSchema, VoIPAccountCreate, PBXExtension, CallRoutingRules, OrderNumbersRequest
from app.schemas.common import ActionResult
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.post("/accounts", response_model=VoIPAccountSchema, status_code=status.HTTP_201_CREATED)
def create_voip_account(
    voip_data: VoIPAccountCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    existing = db.query(VoIPAccount).filter_by(username=voip_data.username).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already exists."
        )
    """Create SIP account."""
    voip_account = VoIPAccount(
        user_id=current_user.id,
        username=voip_data.username,
        plan=voip_data.plan
    )
    db.add(voip_account)
    db.commit()
    db.refresh(voip_account)
    
    return voip_account


@router.get("/accounts", response_model=List[VoIPAccountSchema])
def get_voip_accounts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List SIP accounts."""
    accounts = db.query(VoIPAccount).filter(VoIPAccount.user_id == current_user.id).all()
    return accounts


@router.get("/extensions", response_model=List[PBXExtension])
def get_pbx_extensions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Configure PBX extensions."""
    # Get all extensions for user's VoIP accounts
    accounts = db.query(VoIPAccount).filter(VoIPAccount.user_id == current_user.id).all()
    account_ids = [acc.id for acc in accounts]
    
    extensions = db.query(VoIPExtension).filter(VoIPExtension.account_id.in_(account_ids)).all()
    return extensions


@router.post("/numbers", status_code=status.HTTP_201_CREATED)
def order_phone_numbers(
    request: OrderNumbersRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Order phone numbers (DIDs)."""
    # This is a placeholder implementation
    # In a real app, you'd integrate with telephony providers
    numbers = []
    for i in range(request.quantity):
        numbers.append(f"+1-555-555-{1000 + i:04d}")
    
    return {"numbers": numbers}


@router.post("/call-routing", response_model=ActionResult)
def setup_call_routing(
    routing_data: CallRoutingRules,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Set up call rules/forwarding."""
    # Verify account belongs to user
    account = db.query(VoIPAccount).filter(
        VoIPAccount.id == int(routing_data.account_id),
        VoIPAccount.user_id == current_user.id
    ).first()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="VoIP account not found"
        )
    
    # Clear existing routing rules
    db.query(VoIPCallRouting).filter(VoIPCallRouting.account_id == account.id).delete()
    
    # Add new routing rules
    for rule in routing_data.rules:
        routing_rule = VoIPCallRouting(
            account_id=account.id,
            rule_when=rule.when,
            action=rule.action,
            action_to=rule.to
        )
        db.add(routing_rule)
    
    db.commit()
    
    return ActionResult(success=True, message="Call routing configured")


@router.delete("/accounts/{account_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_voip_account(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete SIP account."""
    account = db.query(VoIPAccount).filter(
        VoIPAccount.id == account_id,
        VoIPAccount.user_id == current_user.id
    ).first()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="VoIP account not found"
        )
    
    db.delete(account)
    db.commit()
    
    return None
