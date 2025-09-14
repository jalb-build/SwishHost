from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.domains import Domain, DomainRecord
from app.models.user import User
from app.schemas.domains import Domain as DomainSchema, DomainCreate, DomainRecord as DomainRecordSchema, DomainRecordCreate, DomainRecordUpdate
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.post("/", response_model=DomainSchema, status_code=status.HTTP_201_CREATED)
def create_domain(
    domain_data: DomainCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    existing = db.query(Domain).filter_by(user_id=current_user.id, domain_name=domain_data.domain_name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Domain already exists for this user."
        )
    """Register/transfer domain."""
    domain = Domain(
        user_id=current_user.id,
        domain_name=domain_data.domain_name,
        registrar=domain_data.registrar
    )
    db.add(domain)
    db.commit()
    db.refresh(domain)
    
    return domain


@router.get("/", response_model=List[DomainSchema])
def get_domains(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List domains under account."""
    domains = db.query(Domain).filter(Domain.user_id == current_user.id).all()
    return domains


@router.get("/{domain_id}/records", response_model=List[DomainRecordSchema])
def get_domain_records(
    domain_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List DNS records."""
    # Verify domain belongs to user
    domain = db.query(Domain).filter(
        Domain.id == domain_id,
        Domain.user_id == current_user.id
    ).first()
    
    if not domain:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Domain not found"
        )
    
    records = db.query(DomainRecord).filter(DomainRecord.domain_id == domain_id).all()
    return records


@router.post("/{domain_id}/records", response_model=DomainRecordSchema, status_code=status.HTTP_201_CREATED)
def add_domain_record(
    domain_id: int,
    record_data: DomainRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Add DNS record."""
    # Verify domain belongs to user
    domain = db.query(Domain).filter(
        Domain.id == domain_id,
        Domain.user_id == current_user.id
    ).first()
    
    if not domain:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Domain not found"
        )
    
    record = DomainRecord(
        domain_id=domain_id,
        type=record_data.type,
        name=record_data.name,
        value=record_data.value,
        ttl=record_data.ttl
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    
    return record


@router.patch("/{domain_id}/records/{record_id}", response_model=DomainRecordSchema)
def update_domain_record(
    domain_id: int,
    record_id: int,
    record_data: DomainRecordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update DNS record."""
    # Verify domain belongs to user
    domain = db.query(Domain).filter(
        Domain.id == domain_id,
        Domain.user_id == current_user.id
    ).first()
    
    if not domain:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Domain not found"
        )
    
    record = db.query(DomainRecord).filter(
        DomainRecord.id == record_id,
        DomainRecord.domain_id == domain_id
    ).first()
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )
    
    # Update record data
    update_dict = record_data.dict(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(record, field, value)
    
    db.commit()
    db.refresh(record)
    
    return record


@router.delete("/{domain_id}/records/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_domain_record(
    domain_id: int,
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete DNS record."""
    # Verify domain belongs to user
    domain = db.query(Domain).filter(
        Domain.id == domain_id,
        Domain.user_id == current_user.id
    ).first()
    
    if not domain:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Domain not found"
        )
    
    record = db.query(DomainRecord).filter(
        DomainRecord.id == record_id,
        DomainRecord.domain_id == domain_id
    ).first()
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )
    
    db.delete(record)
    db.commit()
    
    return None
