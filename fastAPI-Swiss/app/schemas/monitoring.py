from pydantic import BaseModel
from datetime import datetime


class ServerMetrics(BaseModel):
    cpu_percent: float
    mem_percent: float
    disk_percent: float
    net_in_kbs: float
    net_out_kbs: float
    timestamp: datetime


class DatabaseMetrics(BaseModel):
    queries_per_sec: float
    connections: int
    load_average: float
    timestamp: datetime


class SiteMetrics(BaseModel):
    uptime_percent: float
    avg_response_ms: int
    p95_response_ms: int
    timestamp: datetime


class VPNMetrics(BaseModel):
    active_sessions: int
    bandwidth_in_gb: float
    bandwidth_out_gb: float
    timestamp: datetime
