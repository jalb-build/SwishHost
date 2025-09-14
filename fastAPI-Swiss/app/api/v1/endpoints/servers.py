from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.infrastructure import Server
from app.models.user import User
from app.schemas.infrastructure import Server as ServerSchema, ServerCreate, ServerResize
from app.schemas.common import ActionResult
from app.api.deps import get_current_active_user
from typing import List

router = APIRouter()


@router.post("/", response_model=ServerSchema, status_code=status.HTTP_201_CREATED)
def create_server(
    server_data: ServerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create new VM."""
    server = Server(
        user_id=current_user.id,
        region=server_data.region,
        os=server_data.os,
        size=server_data.size
    )
    db.add(server)
    db.commit()
    db.refresh(server)
    
    return server


@router.get("/", response_model=List[ServerSchema])
def get_servers(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all servers for user."""
    offset = (page - 1) * page_size
    servers = db.query(Server).filter(Server.user_id == current_user.id).offset(offset).limit(page_size).all()
    return servers


@router.get("/{server_id}", response_model=ServerSchema)
def get_server(
    server_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get server details."""
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    return server


@router.patch("/{server_id}", response_model=ServerSchema)
def resize_server(
    server_id: int,
    resize_data: ServerResize,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Resize/upgrade server plan."""
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    server.size = resize_data.size
    db.commit()
    db.refresh(server)
    
    return server


@router.delete("/{server_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_server(
    server_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Destroy VM."""
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    db.delete(server)
    db.commit()
    
    return None


@router.post("/{server_id}/start", response_model=ActionResult)
def start_server(
    server_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Start server."""
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    server.status = "running"
    db.commit()
    
    return ActionResult(success=True, message="Server started")


@router.post("/{server_id}/stop", response_model=ActionResult)
def stop_server(
    server_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Stop server."""
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    server.status = "stopped"
    db.commit()
    
    return ActionResult(success=True, message="Server stopped")


@router.post("/{server_id}/reboot", response_model=ActionResult)
def reboot_server(
    server_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Reboot server."""
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    # Server remains in running status after reboot
    return ActionResult(success=True, message="Server rebooted")
