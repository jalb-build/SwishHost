from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.monitoring import MonServerMetrics, MonDbMetrics, MonSiteMetrics, MonVpnMetrics
from app.models.user import User
from app.schemas.monitoring import ServerMetrics, DatabaseMetrics, SiteMetrics, VPNMetrics
from app.api.deps import get_current_active_user
from datetime import datetime

router = APIRouter()


@router.get("/servers/{server_id}", response_model=ServerMetrics)
def get_server_metrics(
    server_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get CPU, RAM, disk, network stats."""
    # Verify server belongs to user
    from app.models.infrastructure import Server
    server = db.query(Server).filter(
        Server.id == server_id,
        Server.user_id == current_user.id
    ).first()
    
    if not server:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Server not found"
        )
    
    # Get latest metrics
    metrics = db.query(MonServerMetrics).filter(
        MonServerMetrics.server_id == server_id
    ).order_by(MonServerMetrics.ts.desc()).first()
    
    if not metrics:
        # Return placeholder data
        return ServerMetrics(
            cpu_percent=0.0,
            mem_percent=0.0,
            disk_percent=0.0,
            net_in_kbs=0.0,
            net_out_kbs=0.0,
            timestamp=datetime.utcnow()
        )
    
    return ServerMetrics(
        cpu_percent=float(metrics.cpu_percent),
        mem_percent=float(metrics.mem_percent),
        disk_percent=float(metrics.disk_percent),
        net_in_kbs=float(metrics.net_in_kbs),
        net_out_kbs=float(metrics.net_out_kbs),
        timestamp=metrics.ts
    )


@router.get("/databases/{db_id}", response_model=DatabaseMetrics)
def get_database_metrics(
    db_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get DB metrics (qps, connections, load)."""
    # Verify database belongs to user
    from app.models.infrastructure import DatabaseInstance
    database = db.query(DatabaseInstance).filter(
        DatabaseInstance.id == db_id,
        DatabaseInstance.user_id == current_user.id
    ).first()
    
    if not database:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Database not found"
        )
    
    # Get latest metrics
    metrics = db.query(MonDbMetrics).filter(
        MonDbMetrics.db_id == db_id
    ).order_by(MonDbMetrics.ts.desc()).first()
    
    if not metrics:
        # Return placeholder data
        return DatabaseMetrics(
            queries_per_sec=0.0,
            connections=0,
            load_average=0.0,
            timestamp=datetime.utcnow()
        )
    
    return DatabaseMetrics(
        queries_per_sec=float(metrics.queries_per_sec),
        connections=metrics.connections,
        load_average=float(metrics.load_average),
        timestamp=metrics.ts
    )


@router.get("/sites/{site_id}", response_model=SiteMetrics)
def get_site_metrics(
    site_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get uptime & response times."""
    # Verify site belongs to user
    from app.models.hosting import HostingSite
    site = db.query(HostingSite).filter(
        HostingSite.id == site_id,
        HostingSite.user_id == current_user.id
    ).first()
    
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hosting site not found"
        )
    
    # Get latest metrics
    metrics = db.query(MonSiteMetrics).filter(
        MonSiteMetrics.site_id == site_id
    ).order_by(MonSiteMetrics.ts.desc()).first()
    
    if not metrics:
        # Return placeholder data
        return SiteMetrics(
            uptime_percent=100.0,
            avg_response_ms=0,
            p95_response_ms=0,
            timestamp=datetime.utcnow()
        )
    
    return SiteMetrics(
        uptime_percent=float(metrics.uptime_percent),
        avg_response_ms=metrics.avg_response_ms,
        p95_response_ms=metrics.p95_response_ms,
        timestamp=metrics.ts
    )


@router.get("/vpn/{vpn_id}", response_model=VPNMetrics)
def get_vpn_metrics(
    vpn_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get active sessions, bandwidth."""
    # Verify VPN account belongs to user
    from app.models.vpn import VPNAccount
    vpn_account = db.query(VPNAccount).filter(
        VPNAccount.id == vpn_id,
        VPNAccount.user_id == current_user.id
    ).first()
    
    if not vpn_account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="VPN account not found"
        )
    
    # Get latest metrics
    metrics = db.query(MonVpnMetrics).filter(
        MonVpnMetrics.vpn_id == vpn_id
    ).order_by(MonVpnMetrics.ts.desc()).first()
    
    if not metrics:
        # Return placeholder data
        return VPNMetrics(
            active_sessions=0,
            bandwidth_in_gb=0.0,
            bandwidth_out_gb=0.0,
            timestamp=datetime.utcnow()
        )
    
    return VPNMetrics(
        active_sessions=metrics.active_sessions,
        bandwidth_in_gb=float(metrics.bandwidth_in_gb),
        bandwidth_out_gb=float(metrics.bandwidth_out_gb),
        timestamp=metrics.ts
    )
