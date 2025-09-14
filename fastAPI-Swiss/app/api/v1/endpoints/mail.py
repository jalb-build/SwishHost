from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.mail import MailDomain, Mailbox, MailboxAlias
from app.models.user import User
from app.schemas.mail import Mailbox as MailboxSchema, MailboxCreate, MailboxUpdate
from app.core.security import get_password_hash
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.post("/domains/{domain}", status_code=status.HTTP_201_CREATED)
def add_mail_domain(
    domain: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Add mail-enabled domain."""
    mail_domain = MailDomain(
        user_id=current_user.id,
        domain=domain
    )
    db.add(mail_domain)
    db.commit()
    db.refresh(mail_domain)
    
    return {"domain": domain, "status": "pending_dns"}


@router.post("/accounts", response_model=MailboxSchema, status_code=status.HTTP_201_CREATED)
def create_mailbox(
    mailbox_data: MailboxCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create mailbox."""
    hashed_password = get_password_hash(mailbox_data.password)
    mailbox = Mailbox(
        user_id=current_user.id,
        domain=mailbox_data.domain,
        username=mailbox_data.username,
        password_hash=hashed_password
    )
    db.add(mailbox)
    db.commit()
    db.refresh(mailbox)
    
    return mailbox


@router.get("/accounts", response_model=List[MailboxSchema])
def get_mailboxes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List mailboxes."""
    mailboxes = db.query(Mailbox).filter(Mailbox.user_id == current_user.id).all()
    return mailboxes


@router.patch("/accounts/{mailbox_id}", response_model=MailboxSchema)
def update_mailbox(
    mailbox_id: int,
    mailbox_data: MailboxUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update mailbox."""
    mailbox = db.query(Mailbox).filter(
        Mailbox.id == mailbox_id,
        Mailbox.user_id == current_user.id
    ).first()
    
    if not mailbox:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mailbox not found"
        )
    
    # Update mailbox data
    update_dict = mailbox_data.dict(exclude_unset=True)
    for field, value in update_dict.items():
        if field == "password" and value:
            setattr(mailbox, "password_hash", get_password_hash(value))
        elif field == "quota":
            setattr(mailbox, "quota_mb", value)
        elif field == "aliases":
            # Handle aliases separately
            pass
        else:
            setattr(mailbox, field, value)
    
    db.commit()
    db.refresh(mailbox)
    
    return mailbox


@router.delete("/accounts/{mailbox_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mailbox(
    mailbox_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete mailbox."""
    mailbox = db.query(Mailbox).filter(
        Mailbox.id == mailbox_id,
        Mailbox.user_id == current_user.id
    ).first()
    
    if not mailbox:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mailbox not found"
        )
    
    db.delete(mailbox)
    db.commit()
    
    return None
