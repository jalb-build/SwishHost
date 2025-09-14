from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Text
from sqlalchemy.sql import func
from app.database import Base
import enum


class HostingPlan(str, enum.Enum):
    BASIC = "basic"
    PRO = "pro"
    BUSINESS = "business"


class HostingSite(Base):
    __tablename__ = "hosting_sites"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    domain = Column(String(255), nullable=False)
    plan = Column(Enum(HostingPlan), nullable=False)
    ftp_user = Column(String(100), nullable=True)
    sftp_host = Column(String(255), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class DeploymentMethod(str, enum.Enum):
    ZIP = "zip"
    GIT = "git"


class DeploymentStatus(str, enum.Enum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"


class HostingDeployment(Base):
    __tablename__ = "hosting_deployments"

    id = Column(BigInteger, primary_key=True, index=True)
    site_id = Column(BigInteger, nullable=False, index=True)
    method = Column(Enum(DeploymentMethod), nullable=False)
    git_repo = Column(String(512), nullable=True)
    git_branch = Column(String(120), nullable=True)
    file_key = Column(String(512), nullable=True)
    status = Column(Enum(DeploymentStatus), nullable=False, default=DeploymentStatus.QUEUED)
    message = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
