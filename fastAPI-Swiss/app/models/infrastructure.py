from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Text
from sqlalchemy.sql import func
from app.database import Base
import enum


class ServerSize(str, enum.Enum):
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


class ServerStatus(str, enum.Enum):
    RUNNING = "running"
    STOPPED = "stopped"
    PROVISIONING = "provisioning"
    ERROR = "error"


class Server(Base):
    __tablename__ = "servers"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    region = Column(String(50), nullable=False)
    os = Column(String(50), nullable=False)
    size = Column(Enum(ServerSize), nullable=False)
    status = Column(Enum(ServerStatus), nullable=False, default=ServerStatus.PROVISIONING)
    ip = Column(String(45), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class DatabaseType(str, enum.Enum):
    MYSQL = "MySQL"
    POSTGRESQL = "PostgreSQL"
    MARIADB = "MariaDB"
    MONGODB = "MongoDB"


class DatabaseStatus(str, enum.Enum):
    RUNNING = "running"
    PROVISIONING = "provisioning"
    STOPPED = "stopped"
    ERROR = "error"


class DatabaseInstance(Base):
    __tablename__ = "db_instances"

    id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    db_type = Column(Enum(DatabaseType), nullable=False)
    name = Column(String(128), nullable=False)
    status = Column(Enum(DatabaseStatus), nullable=False, default=DatabaseStatus.PROVISIONING)
    connection_uri = Column(Text, nullable=True)
    region = Column(String(50), nullable=True)
    size = Column(Enum(ServerSize), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


class DatabaseBackup(Base):
    __tablename__ = "db_backups"

    id = Column(BigInteger, primary_key=True, index=True)
    db_id = Column(BigInteger, nullable=False, index=True)
    created_at = Column(DateTime, nullable=False)
    size_gb = Column(String(10), nullable=False)
