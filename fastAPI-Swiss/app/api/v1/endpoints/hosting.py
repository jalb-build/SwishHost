from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.hosting import HostingSite, HostingDeployment
from app.models.user import User
from app.schemas.hosting import HostingSite as HostingSiteSchema, HostingSiteCreate
from app.schemas.common import ActionResult
from app.api.deps import get_current_active_user
from typing import List, Optional

router = APIRouter()


@router.post("/sites", response_model=HostingSiteSchema, status_code=status.HTTP_201_CREATED)
def create_hosting_site(
    site_data: HostingSiteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create hosting instance."""
    site = HostingSite(
        user_id=current_user.id,
        domain=site_data.domain,
        plan=site_data.plan
    )
    db.add(site)
    db.commit()
    db.refresh(site)
    
    return site


@router.get("/sites", response_model=List[HostingSiteSchema])
def get_hosting_sites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List hosted websites."""
    sites = db.query(HostingSite).filter(HostingSite.user_id == current_user.id).all()
    return sites


@router.get("/sites/{site_id}", response_model=HostingSiteSchema)
def get_hosting_site(
    site_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Hosting site details (incl. FTP/SFTP credentials)."""
    site = db.query(HostingSite).filter(
        HostingSite.id == site_id,
        HostingSite.user_id == current_user.id
    ).first()
    
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hosting site not found"
        )
    
    return site


@router.post("/sites/{site_id}", response_model=ActionResult)
def deploy_site(
    site_id: int,
    file: Optional[UploadFile] = File(None),
    git_repo: Optional[str] = Form(None),
    branch: Optional[str] = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Deploy site (zip/git)."""
    site = db.query(HostingSite).filter(
        HostingSite.id == site_id,
        HostingSite.user_id == current_user.id
    ).first()
    
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hosting site not found"
        )
    
    # Create deployment record
    deployment = HostingDeployment(
        site_id=site_id,
        method="zip" if file else "git",
        git_repo=git_repo,
        git_branch=branch,
        status="queued"
    )
    db.add(deployment)
    db.commit()
    
    return ActionResult(success=True, message="Site deployment queued")


@router.delete("/sites/{site_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hosting_site(
    site_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete hosting site."""
    site = db.query(HostingSite).filter(
        HostingSite.id == site_id,
        HostingSite.user_id == current_user.id
    ).first()
    
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hosting site not found"
        )
    
    db.delete(site)
    db.commit()
    
    return None
