from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, billing, servers, databases, domains, hosting, vpn, mail, voip, monitoring, logs, admin

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(billing.router, prefix="/billing", tags=["Billing"])
api_router.include_router(servers.router, prefix="/servers", tags=["Servers"])
api_router.include_router(databases.router, prefix="/databases", tags=["Databases"])
api_router.include_router(domains.router, prefix="/domains", tags=["Domains"])
api_router.include_router(hosting.router, prefix="/hosting", tags=["Hosting"])
api_router.include_router(vpn.router, prefix="/vpn", tags=["VPN"])
api_router.include_router(mail.router, prefix="/mail", tags=["Mail"])
api_router.include_router(voip.router, prefix="/voip", tags=["VoIP"])
api_router.include_router(monitoring.router, prefix="/monitoring", tags=["Monitoring"])
api_router.include_router(logs.router, prefix="/logs", tags=["Logs"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin"])
