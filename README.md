# Good Tenant Engine - Backend API

An automated trust & collections layer for South African private landlords.

## Overview

This FastAPI backend provides the core infrastructure for:
- **Living Ledger**: Automated payment reconciliation via Stitch/Peach API
- **Locked Collection**: Variable DebiCheck mandates for secure rent collection
- **Statement Scraper**: OCR-based utility bill processing for COJ/STSS

## Project Structure

```
backend/
├── app/
│   ├── routers/           # API endpoints
│   │   ├── tenants.py     # Tenant management
│   │   ├── landlords.py   # Landlord & property management
│   │   ├── payments.py    # Payment & DebiCheck operations
│   │   ├── utilities.py   # Utility billing & OCR
│   │   ├── leases.py      # Lease generation & management
│   │   ├── verification.py # Identity & credit checks
│   │   └── dashboard.py   # Analytics & reporting
│   ├── schemas/           # Pydantic models for validation
│   ├── services/          # Business logic layer
│   │   ├── payment_service.py       # Stitch/Netcash integration
│   │   ├── verification_service.py  # SmileID/DHA integration
│   │   ├── ocr_service.py          # Bill parsing
│   │   ├── notification_service.py  # WhatsApp/Email
│   │   └── lease_service.py        # PDF generation
│   ├── models/            # Database models (SQLAlchemy)
│   ├── utils/             # Helper functions
│   ├── config.py          # Environment configuration
│   ├── dependencies.py    # FastAPI dependencies
│   └── main.py           # Application entry point
├── pyproject.toml        # Project configuration for uv
├── requirements.txt      # Dependencies (legacy support)
└── README.md
```

## Setup with UV (Recommended)

### 1. Install UV

```bash
# Install uv package manager
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Create Virtual Environment

```bash
cd backend
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Install all dependencies
uv pip install -r requirements.txt

# Or use pyproject.toml (recommended)
uv pip install -e .

# Install dev dependencies
uv pip install -e ".[dev]"
```

### 4. Environment Configuration

```bash
cp .env.example .env
# Edit .env with your API keys and configuration
```

**Key environment variables**:
- `DATABASE_URL` - PostgreSQL connection string
- `STITCH_API_KEY` - Stitch API for virtual accounts
- `NETCASH_SERVICE_KEY` - Netcash for DebiCheck
- `SMILE_ID_API_KEY` - SmileID for verification
- `WHATSAPP_API_KEY` - WhatsApp Business API

### 5. Run the Server

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: `http://localhost:8000`
- Interactive Docs: `http://localhost:8000/api/docs`
- ReDoc: `http://localhost:8000/api/redoc`

---

## Alternative Setup (pip/pipenv)

If you prefer traditional package managers:

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

---

## Database Setup

### PostgreSQL (Production)

```bash
# Install PostgreSQL
# Ubuntu/Debian
sudo apt install postgresql postgresql-contrib

# macOS
brew install postgresql

# Create database
createdb vouch_db

# Update .env
DATABASE_URL=postgresql://user:password@localhost:5432/vouch_db
```

### SQLite (Development)

```bash
# Already configured in .env.example
DATABASE_URL=sqlite:///./vouch.db
```

### Run Migrations

```bash
# Initialize Alembic
uv run alembic init alembic

# Create migration
uv run alembic revision --autogenerate -m "Initial migration"

# Apply migration
uv run alembic upgrade head
```

---

## API Endpoints

### Authentication
**Note**: Auth endpoints will be available after adding auth submodule

### Tenants
- `POST /api/v1/tenants/` - Create tenant
- `GET /api/v1/tenants/{tenant_id}` - Get tenant details
- `POST /api/v1/tenants/onboarding` - Start onboarding process
- `POST /api/v1/tenants/{tenant_id}/documents/upload` - Upload documents

### Landlords
- `POST /api/v1/landlords/` - Register landlord
- `GET /api/v1/landlords/me` - Get current landlord profile
- `POST /api/v1/landlords/properties` - Add property
- `GET /api/v1/landlords/properties` - List properties
- `GET /api/v1/landlords/statistics` - Portfolio statistics

### Payments (Living Ledger + DebiCheck)
- `POST /api/v1/payments/virtual-account/{tenant_id}` - Create virtual account
- `GET /api/v1/payments/virtual-account/{tenant_id}` - Get virtual account
- `POST /api/v1/payments/webhook/payment-received` - Payment webhook (Stitch/Peach)
- `POST /api/v1/payments/debicheck/mandate` - Setup DebiCheck mandate
- `GET /api/v1/payments/debicheck/mandate/{tenant_id}` - Get mandate status
- `POST /api/v1/payments/debicheck/collect` - Initiate collection
- `GET /api/v1/payments/history/{tenant_id}` - Payment history
- `GET /api/v1/payments/reconciliation/{property_id}` - Monthly reconciliation

### Utilities (Statement Scraper)
- `POST /api/v1/utilities/bills/upload` - Upload utility bill PDF
- `POST /api/v1/utilities/bills/parse` - Trigger OCR parsing
- `GET /api/v1/utilities/bills/{property_id}` - Get property bills
- `POST /api/v1/utilities/invoices/generate` - Generate tenant invoice
- `GET /api/v1/utilities/invoices/{tenant_id}` - Get tenant invoices
- `POST /api/v1/utilities/disputes` - Create bill dispute
- `PUT /api/v1/utilities/disputes/{dispute_id}/resolve` - Resolve dispute

### Verification
- `POST /api/v1/verification/identity` - Verify tenant identity (SmileID)
- `POST /api/v1/verification/identity/selfie` - Upload selfie
- `POST /api/v1/verification/identity/id-document` - Upload ID document
- `GET /api/v1/verification/identity/{tenant_id}` - Get verification status
- `POST /api/v1/verification/credit-check/{tenant_id}` - Run credit check
- `POST /api/v1/verification/application-fee/{tenant_id}` - Charge application fee

### Leases
- `POST /api/v1/leases/` - Create lease
- `GET /api/v1/leases/{lease_id}` - Get lease details
- `GET /api/v1/leases/property/{property_id}` - Get property leases
- `GET /api/v1/leases/tenant/{tenant_id}` - Get tenant leases
- `PUT /api/v1/leases/{lease_id}` - Update lease
- `POST /api/v1/leases/{lease_id}/generate-pdf` - Generate lease PDF
- `POST /api/v1/leases/{lease_id}/activate` - Activate lease
- `POST /api/v1/leases/{lease_id}/terminate` - Terminate lease

### Dashboard
- `GET /api/v1/dashboard/overview?landlord_id={id}` - Portfolio overview
- `GET /api/v1/dashboard/payments/{landlord_id}` - Payment dashboard
- `GET /api/v1/dashboard/properties/{landlord_id}` - Properties dashboard
- `GET /api/v1/dashboard/analytics/{landlord_id}` - Analytics & trends
- `GET /api/v1/dashboard/notifications/{landlord_id}` - Notifications

---

## Development

### Code Formatting

```bash
# Format code
uv run black app/

# Check formatting
uv run black --check app/
```

### Linting

```bash
uv run flake8 app/
```

### Type Checking

```bash
uv run mypy app/
```

### Testing

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app --cov-report=html

# Run specific test file
uv run pytest tests/test_payments.py
```

---

## Background Jobs (Celery)

### Setup Redis

```bash
# Using Docker
docker run -d -p 6379:6379 redis

# Or install locally
# Ubuntu/Debian
sudo apt install redis-server

# macOS
brew install redis
```

### Run Celery Worker

```bash
# Start worker
uv run celery -A app.tasks worker --loglevel=info

# Start beat scheduler (for periodic tasks)
uv run celery -A app.tasks beat --loglevel=info
```

---

## Deployment

### Railway (Recommended)

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Initialize project
railway init

# Deploy
railway up
```

### Docker

```bash
# Build image
docker build -t good-tenant-engine .

# Run container
docker run -p 8000:8000 --env-file .env good-tenant-engine
```

---

## Business Model

### Revenue Streams (at 1,000 units)

| Stream | Cost | Price | Margin | Who Pays |
|--------|------|-------|--------|----------|
| Tenant Application | R40 | R150-200 | ~75% | Tenant |
| Lease Generation | R0 | R200 | 100% | Landlord |
| Monthly SaaS | R10 | R50-90 | ~85% | Landlord |
| Collection Fee | R5-8 | R15-20 | ~50% | Tenant |

**Projected Monthly Revenue**: R70,000 - R90,000

---

## Development Roadmap

See [TODO.md](../TODO.md) for detailed implementation roadmap.

### Phase 1: MVP (4-6 weeks)
- [ ] Authentication system
- [ ] Database setup
- [ ] Stitch API integration (Living Ledger)
- [ ] Netcash DebiCheck (fixed mandates)
- [ ] Basic landlord dashboard

### Phase 2: Growth (6-8 weeks)
- [ ] SmileID verification
- [ ] Credit bureau integration
- [ ] Variable DebiCheck mandates
- [ ] WhatsApp invoice delivery
- [ ] Digital lease generation

### Phase 3: Scale (8-10 weeks)
- [ ] OCR for utility bills (automated)
- [ ] Tenant credit building
- [ ] Advanced analytics
- [ ] Mobile app (optional)

---

## Contributing

This is a private SaaS project. For questions or contributions, contact the development team.

---

## Support

- **Documentation**: See [TODO.md](../TODO.md)
- **Issues**: Create an issue in the repository
- **Email**: dev@goodtenant.co.za

---

## License

Proprietary - All rights reserved

---

**Last Updated**: 2025-12-14
**Version**: 0.1.0
