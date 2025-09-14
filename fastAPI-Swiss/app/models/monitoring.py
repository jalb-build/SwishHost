from sqlalchemy import Column, BigInteger, DateTime, Numeric, Integer
from sqlalchemy.sql import func
from app.database import Base


class MonServerMetrics(Base):
    __tablename__ = "mon_server_metrics"

    id = Column(BigInteger, primary_key=True, index=True)
    server_id = Column(BigInteger, nullable=False, index=True)
    cpu_percent = Column(Numeric(5, 2), nullable=False)
    mem_percent = Column(Numeric(5, 2), nullable=False)
    disk_percent = Column(Numeric(5, 2), nullable=False)
    net_in_kbs = Column(Numeric(12, 2), nullable=False)
    net_out_kbs = Column(Numeric(12, 2), nullable=False)
    ts = Column(DateTime, nullable=False)


class MonDbMetrics(Base):
    __tablename__ = "mon_db_metrics"

    id = Column(BigInteger, primary_key=True, index=True)
    db_id = Column(BigInteger, nullable=False, index=True)
    queries_per_sec = Column(Numeric(10, 2), nullable=False)
    connections = Column(Integer, nullable=False)
    load_average = Column(Numeric(6, 2), nullable=False)
    ts = Column(DateTime, nullable=False)


class MonSiteMetrics(Base):
    __tablename__ = "mon_site_metrics"

    id = Column(BigInteger, primary_key=True, index=True)
    site_id = Column(BigInteger, nullable=False, index=True)
    uptime_percent = Column(Numeric(6, 2), nullable=False)
    avg_response_ms = Column(Integer, nullable=False)
    p95_response_ms = Column(Integer, nullable=False)
    ts = Column(DateTime, nullable=False)


class MonVpnMetrics(Base):
    __tablename__ = "mon_vpn_metrics"

    id = Column(BigInteger, primary_key=True, index=True)
    vpn_id = Column(BigInteger, nullable=False, index=True)
    active_sessions = Column(Integer, nullable=False)
    bandwidth_in_gb = Column(Numeric(12, 2), nullable=False)
    bandwidth_out_gb = Column(Numeric(12, 2), nullable=False)
    ts = Column(DateTime, nullable=False)
