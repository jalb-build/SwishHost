# SwishHost FastAPI Backend

A comprehensive FastAPI backend for the SwishHost platform, providing APIs for managing users, billing, infrastructure, monitoring, and admin operations.

## Features

- **Authentication & Authorization**: JWT-based authentication with refresh tokens
- **User Management**: User registration, profile management, and role-based access control
- **Billing System**: Plans, subscriptions, invoices, and payment methods
- **Infrastructure Management**: 
  - Cloud servers (IaaS)
  - Database instances (DBaaS)
  - Domain and DNS management
  - Web hosting
  - VPN services
  - Mail services
  - VoIP services
- **Monitoring**: Real-time metrics for servers, databases, sites, and VPN
- **Logging**: Activity, billing, and security logs
- **Admin Panel**: Administrative endpoints for platform management

## Database Schema

The application uses MariaDB/MySQL with a comprehensive schema supporting:
- User authentication and roles
- Billing and subscription management
- Infrastructure provisioning and monitoring
- Domain and DNS management
- Hosting and deployment services
- VPN and VoIP services
- Mail services
- Activity logging and support tickets

## API Documentation

The API follows the OpenAPI 3.1 specification and provides:
- Interactive Swagger UI at `/docs`
- ReDoc documentation at `/redoc`
- OpenAPI JSON schema at `/v1/openapi.json`

## Quick Start

### Prerequisites

- Python 3.8+
- MariaDB/MySQL 10.6+
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd fastAPI-Swiss
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp env.example .env
# Edit .env with your database credentials and other settings
```

5. Set up the database:
```bash
# Create the database
mysql -u root -p -e "CREATE DATABASE swishhost CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Run migrations
alembic upgrade head
```

6. Start the development server:
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## Environment Variables

Create a `.env` file with the following variables:

```env
# Database Configuration
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/swishhost

# JWT Configuration
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# API Configuration
API_V1_STR=/v1
PROJECT_NAME=SwishHost API

# CORS
BACKEND_CORS_ORIGINS=["http://localhost:3000", "http://localhost:8080"]

# Environment
ENVIRONMENT=development
```

## API Endpoints

### Authentication
- `POST /v1/auth/login` - User login
- `POST /v1/auth/logout` - User logout
- `POST /v1/auth/refresh` - Refresh access token
- `POST /v1/auth/2fa/verify` - Verify 2FA code

### Users
- `POST /v1/users` - Create user account
- `GET /v1/users/{id}` - Get user details
- `PATCH /v1/users/{id}` - Update user profile
- `DELETE /v1/users/{id}` - Delete user account

### Billing
- `GET /v1/billing/plans` - List available plans
- `POST /v1/billing/subscribe` - Subscribe to a plan
- `GET /v1/billing/invoices` - Get customer invoices
- `GET /v1/billing/payment-methods` - List payment methods
- `POST /v1/billing/payment-methods` - Add payment method
- `GET /v1/billing/usage` - Get usage summary

### Servers (IaaS)
- `POST /v1/servers` - Create new VM
- `GET /v1/servers` - List user's servers
- `GET /v1/servers/{id}` - Get server details
- `PATCH /v1/servers/{id}` - Resize server
- `DELETE /v1/servers/{id}` - Destroy VM
- `POST /v1/servers/{id}/start` - Start server
- `POST /v1/servers/{id}/stop` - Stop server
- `POST /v1/servers/{id}/reboot` - Reboot server

### Databases (DBaaS)
- `POST /v1/databases` - Create DB instance
- `GET /v1/databases` - List DB instances
- `GET /v1/databases/{id}` - Get database details
- `PATCH /v1/databases/{id}` - Update DB instance
- `DELETE /v1/databases/{id}` - Delete DB instance
- `POST /v1/databases/{id}/backup` - Trigger backup
- `GET /v1/databases/{id}/backups` - List backups

### Domains & DNS
- `POST /v1/domains` - Register/transfer domain
- `GET /v1/domains` - List user's domains
- `GET /v1/domains/{id}/records` - List DNS records
- `POST /v1/domains/{id}/records` - Add DNS record
- `PATCH /v1/domains/{id}/records/{record_id}` - Update DNS record
- `DELETE /v1/domains/{id}/records/{record_id}` - Delete DNS record

### Hosting
- `POST /v1/hosting/sites` - Create hosting instance
- `GET /v1/hosting/sites` - List hosted websites
- `GET /v1/hosting/sites/{id}` - Get site details
- `POST /v1/hosting/sites/{id}/deploy` - Deploy site
- `DELETE /v1/hosting/sites/{id}` - Delete hosting site

### VPN
- `POST /v1/vpn/accounts` - Create VPN account
- `GET /v1/vpn/accounts` - List VPN accounts
- `GET /v1/vpn/config/{account_id}` - Download VPN config
- `DELETE /v1/vpn/accounts/{account_id}` - Delete VPN account

### Mail
- `POST /v1/mail/domains` - Add mail-enabled domain
- `POST /v1/mail/accounts` - Create mailbox
- `GET /v1/mail/accounts` - List mailboxes
- `PATCH /v1/mail/accounts/{id}` - Update mailbox
- `DELETE /v1/mail/accounts/{id}` - Delete mailbox

### VoIP
- `POST /v1/voip/accounts` - Create SIP account
- `GET /v1/voip/accounts` - List SIP accounts
- `GET /v1/voip/extensions` - Configure PBX extensions
- `POST /v1/voip/numbers` - Order phone numbers
- `POST /v1/voip/call-routing` - Set up call routing
- `DELETE /v1/voip/accounts/{id}` - Delete SIP account

### Monitoring
- `GET /v1/monitoring/servers/{id}` - Get server metrics
- `GET /v1/monitoring/databases/{id}` - Get DB metrics
- `GET /v1/monitoring/sites/{id}` - Get site metrics
- `GET /v1/monitoring/vpn/{id}` - Get VPN metrics

### Logs
- `GET /v1/logs/activity` - Get activity logs
- `GET /v1/logs/billing` - Get billing logs
- `GET /v1/logs/security` - Get security logs

### Admin
- `GET /v1/admin/users` - List all users (admin only)
- `GET /v1/admin/servers` - List all servers (admin only)
- `GET /v1/admin/billing` - Revenue overview (admin only)
- `GET /v1/admin/support/tickets` - Support tickets (admin only)

## Database Migrations

The project uses Alembic for database migrations:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback to previous version
alembic downgrade -1
```

## Development

### Code Structure

```
app/
├── api/                    # API routes and endpoints
│   ├── v1/
│   │   ├── endpoints/      # Individual endpoint modules
│   │   └── api.py         # API router configuration
│   └── deps.py            # Dependencies and authentication
├── core/                   # Core configuration and utilities
│   ├── config.py          # Application settings
│   └── security.py        # Authentication and security
├── models/                 # SQLAlchemy database models
├── schemas/                # Pydantic schemas for request/response
└── main.py                # FastAPI application entry point
```

### Testing

Run tests with pytest:

```bash
pytest
```

### Code Quality

Format code with black:

```bash
black app/
```

Lint with flake8:

```bash
flake8 app/
```

## Production Deployment

1. Set `ENVIRONMENT=production` in your environment variables
2. Use a production WSGI server like Gunicorn with Uvicorn workers
3. Set up proper database credentials and connection pooling
4. Configure reverse proxy (nginx) for SSL termination
5. Set up monitoring and logging
6. Use environment-specific configuration management

## License

This project is licensed under the MIT License.
