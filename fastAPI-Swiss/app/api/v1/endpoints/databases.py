from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.infrastructure import DatabaseInstance, DatabaseBackup
from app.models.user import User
from app.schemas.infrastructure import Database as DatabaseSchema, DatabaseCreate, DatabaseUpdate, DatabaseBackup as DatabaseBackupSchema
from app.schemas.common import ActionResult
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.post("/", response_model=DatabaseSchema, status_code=status.HTTP_201_CREATED)
def create_database(
    db_data: DatabaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create DB instance."""
    database = DatabaseInstance(
        user_id=current_user.id,
        db_type=db_data.db_type,
        name=db_data.name,
        region=db_data.region,
        size=db_data.size
    )
    db.add(database)
    db.commit()
    db.refresh(database)
    
    return database


@router.get("/", response_model=List[DatabaseSchema])
def get_databases(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List DB instances."""
    offset = (page - 1) * page_size
    databases = db.query(DatabaseInstance).filter(DatabaseInstance.user_id == current_user.id).offset(offset).limit(page_size).all()
    return databases


@router.get("/{db_id}", response_model=DatabaseSchema)
def get_database(
    db_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get database details."""
    database = db.query(DatabaseInstance).filter(
        DatabaseInstance.id == db_id,
        DatabaseInstance.user_id == current_user.id
    ).first()
    
    if not database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Database not found"
        )
    
    return database


@router.patch("/{db_id}", response_model=DatabaseSchema)
def update_database(
    db_id: int,
    update_data: DatabaseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update DB instance (scale/backup settings)."""
    database = db.query(DatabaseInstance).filter(
        DatabaseInstance.id == db_id,
        DatabaseInstance.user_id == current_user.id
    ).first()
    
    if not database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Database not found"
        )
    
    # Update database data
    update_dict = update_data.dict(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(database, field, value)
    
    db.commit()
    db.refresh(database)
    
    return database


@router.delete("/{db_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_database(
    db_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete DB instance."""
    database = db.query(DatabaseInstance).filter(
        DatabaseInstance.id == db_id,
        DatabaseInstance.user_id == current_user.id
    ).first()
    
    if not database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Database not found"
        )
    
    db.delete(database)
    db.commit()
    
    return None


@router.post("/{db_id}/backup", response_model=ActionResult)
def trigger_backup(
    db_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Trigger backup."""
    database = db.query(DatabaseInstance).filter(
        DatabaseInstance.id == db_id,
        DatabaseInstance.user_id == current_user.id
    ).first()
    
    if not database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Database not found"
        )
    
    return ActionResult(success=True, message="Backup triggered")


@router.get("/{db_id}/backups", response_model=List[DatabaseBackupSchema])
def get_backups(
    db_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List backups."""
    database = db.query(DatabaseInstance).filter(
        DatabaseInstance.id == db_id,
        DatabaseInstance.user_id == current_user.id
    ).first()
    
    if not database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Database not found"
        )
    
    backups = db.query(DatabaseBackup).filter(DatabaseBackup.db_id == db_id).all()
    return backups
