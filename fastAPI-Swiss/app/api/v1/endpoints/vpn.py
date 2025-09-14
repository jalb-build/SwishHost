from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.vpn import VPNAccount
from app.models.user import User
from app.schemas.vpn import VPNAccount as VPNAccountSchema, VPNAccountCreate
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.post("/accounts", response_model=VPNAccountSchema, status_code=status.HTTP_201_CREATED)
def create_vpn_account(
    vpn_data: VPNAccountCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create VPN account."""
    vpn_account = VPNAccount(
        user_id=current_user.id,
        username=vpn_data.username,
        plan=vpn_data.plan
    )
    db.add(vpn_account)
    db.commit()
    db.refresh(vpn_account)
    
    return vpn_account


@router.get("/accounts", response_model=List[VPNAccountSchema])
def get_vpn_accounts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List VPN accounts."""
    accounts = db.query(VPNAccount).filter(VPNAccount.user_id == current_user.id).all()
    return accounts


@router.get("/config/{account_id}")
def get_vpn_config(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Download OpenVPN/WireGuard config."""
    account = db.query(VPNAccount).filter(
        VPNAccount.id == account_id,
        VPNAccount.user_id == current_user.id
    ).first()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="VPN account not found"
        )
    
    # This is a placeholder - return a sample config
    config_content = f"""# OpenVPN Config for {account.username}
client
dev tun
proto udp
remote vpn.swishhost.com 1194
resolv-retry infinite
nobind
persist-key
persist-tun
ca ca.crt
cert {account.username}.crt
key {account.username}.key
cipher AES-256-CBC
verb 3
"""
    
    return {"content": config_content, "filename": f"{account.username}.ovpn"}


@router.delete("/accounts/{account_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vpn_account(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete VPN account."""
    account = db.query(VPNAccount).filter(
        VPNAccount.id == account_id,
        VPNAccount.user_id == current_user.id
    ).first()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="VPN account not found"
        )
    
    db.delete(account)
    db.commit()
    
    return None
