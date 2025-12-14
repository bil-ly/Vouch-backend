# Good Tenant Engine - Implementation Roadmap

## Project Setup

### Package Manager: UV
We're using `uv` as the package manager for faster dependency management.

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Setup backend
cd backend
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt

# Run the server
uv run uvicorn app.main:app --reload
```

---

## ✅ Completed

- [x] Project structure (backend + frontend directories)
- [x] Git repositories initialized
- [x] FastAPI application structure
- [x] Router modules with dummy implementations
  - [x] Tenants
  - [x] Landlords
  - [x] Payments (Living Ledger + DebiCheck)
  - [x] Utilities (Statement Scraper)
  - [x] Leases
  - [x] Verification
  - [x] Dashboard
- [x] Pydantic schemas for request/response validation
- [x] Service layer structure
- [x] Configuration management
- [x] Environment variables template (.env.example)
- [x] South African validation utilities (ID, phone, bank account)
- [x] Requirements.txt with all dependencies
- [x] README documentation

---

## 🔲 Phase 1: MVP (Minimum Viable Product)

**Goal**: Secure rent collection with basic features
**Timeline**: 4-6 weeks
**Revenue Target**: First 50 landlords (200 units)

### 1.1 Authentication System

**Priority**: HIGH
**Effort**: Medium

```bash
# Add auth submodule
git submodule add <your-auth-repo-url> backend/auth

# Update dependencies.py
# Uncomment auth imports in all routers
```

**Tasks**:
- [ ] Add authentication library as git submodule
- [ ] Implement JWT token generation and validation
- [ ] Create user registration endpoint for landlords
- [ ] Create login/logout endpoints
- [ ] Add password hashing (bcrypt)
- [ ] Implement role-based access control (landlord/tenant/admin)
- [ ] Add refresh token mechanism
- [ ] Update all router endpoints to use auth dependencies

**Files to update**:
- `backend/app/dependencies.py` - Uncomment auth imports
- `backend/app/routers/*.py` - Uncomment `current_user` dependencies
- `backend/app/main.py` - Add auth router

---

### 1.2 Database Setup

**Priority**: HIGH
**Effort**: High

```bash
# Install additional packages
uv pip install alembic asyncpg  # For PostgreSQL

# Initialize Alembic
cd backend
uv run alembic init alembic

# Create database models
# Run migrations
uv run alembic revision --autogenerate -m "Initial migration"
uv run alembic upgrade head
```

**Tasks**:
- [ ] Set up PostgreSQL database (or SQLite for dev)
- [ ] Create SQLAlchemy models in `app/models/`:
  - [ ] `landlord.py` - Landlord model
  - [ ] `property.py` - Property model
  - [ ] `tenant.py` - Tenant model
  - [ ] `lease.py` - Lease model
  - [ ] `payment.py` - Payment, VirtualAccount, DebiCheckMandate models
  - [ ] `utility_bill.py` - UtilityBill, Invoice, Dispute models
  - [ ] `verification.py` - Verification, CreditCheck models
- [ ] Set up Alembic for database migrations
- [ ] Create database session dependency in `dependencies.py`
- [ ] Implement CRUD operations in each service

**Files to create**:
- `backend/app/models/landlord.py`
- `backend/app/models/property.py`
- `backend/app/models/tenant.py`
- `backend/app/models/lease.py`
- `backend/app/models/payment.py`
- `backend/app/models/utility_bill.py`
- `backend/app/models/verification.py`
- `backend/app/database.py` - Database connection and session management
- `backend/alembic/` - Migration scripts

---

### 1.3 Stitch API Integration (Living Ledger)

**Priority**: HIGH
**Effort**: Medium

**Documentation**: https://stitch.money/docs

**Tasks**:
- [ ] Sign up for Stitch API account
- [ ] Add API credentials to `.env`
- [ ] Implement virtual account creation in `payment_service.py`
- [ ] Set up webhook endpoint for payment notifications
- [ ] Implement webhook signature verification
- [ ] Handle payment received events
- [ ] Update dashboard to show real-time payment status
- [ ] Test with Stitch sandbox environment
- [ ] Implement error handling and retries

**Files to update**:
- `backend/app/services/payment_service.py`
- `backend/app/routers/payments.py` - Webhook endpoint
- `backend/.env` - Add `STITCH_API_KEY`

**Alternative**: If Stitch is not available, use **Peach Payments** with similar implementation.

---

### 1.4 Netcash DebiCheck Integration (Locked Collection)

**Priority**: HIGH
**Effort**: High

**Documentation**: https://netcash.co.za/debicheck

**Tasks**:
- [ ] Sign up for Netcash account
- [ ] Get DebiCheck service key
- [ ] Implement mandate creation (start with fixed mandates)
- [ ] Create mandate authorization flow
- [ ] Implement mandate status checking
- [ ] Implement collection request submission
- [ ] Handle collection responses and failures
- [ ] Store mandate and collection records in database
- [ ] Create tenant-facing mandate authorization UI flow
- [ ] Test in Netcash sandbox

**Files to update**:
- `backend/app/services/payment_service.py`
- `backend/app/routers/payments.py`
- `backend/app/models/payment.py`

**Constraint Handling**:
- Implement "No Mandate = No Keys" logic in lease activation
- Block lease activation until mandate status is "ACCEPTED"

---

### 1.5 Manual Tenant Onboarding

**Priority**: HIGH
**Effort**: Low

**Tasks**:
- [ ] Create landlord form to manually enter tenant details
- [ ] Implement tenant creation endpoint
- [ ] Link tenant to property
- [ ] Generate virtual account for tenant
- [ ] Send welcome email/SMS to tenant
- [ ] Create simple tenant dashboard (view rent, payments)

**Files to update**:
- `backend/app/routers/tenants.py`
- Frontend (TBD)

---

### 1.6 Payment Dashboard (Living Ledger UI)

**Priority**: HIGH
**Effort**: Medium

**Tasks**:
- [ ] Create landlord dashboard showing all properties
- [ ] Display payment status for each tenant (PAID/PENDING/OVERDUE)
- [ ] Use green/yellow/red color coding
- [ ] Show monthly reconciliation view
- [ ] Display total collected vs expected
- [ ] Add filtering by property, date range
- [ ] Real-time updates when webhook fires

**Files to update**:
- `backend/app/routers/dashboard.py`
- Frontend (TBD)

---

## 🔲 Phase 2: Growth Features

**Goal**: Automated verification and variable billing
**Timeline**: 6-8 weeks
**Revenue Target**: 500 units

### 2.1 SmileID Integration (Biometric Verification)

**Priority**: MEDIUM
**Effort**: High

**Documentation**: https://docs.smileidentity.com/

**Tasks**:
- [ ] Sign up for SmileID account
- [ ] Implement selfie upload endpoint
- [ ] Implement ID document upload endpoint
- [ ] Integrate with SmileID biometric verification API
- [ ] Handle verification results
- [ ] Store verification records
- [ ] Implement fallback for DHA downtime (provisional verification)
- [ ] Add re-verification when DHA comes back online
- [ ] Create tenant-facing verification UI

**Files to update**:
- `backend/app/services/verification_service.py`
- `backend/app/routers/verification.py`
- `backend/app/models/verification.py`

---

### 2.2 DHA Integration (Home Affairs Verification)

**Priority**: MEDIUM
**Effort**: Medium

**Tasks**:
- [ ] Research DHA API access (may require government approval)
- [ ] Implement ID number validation against DHA database
- [ ] Handle DHA downtime gracefully
- [ ] Implement provisional acceptance with retry queue
- [ ] Background job to retry failed DHA checks

**Files to update**:
- `backend/app/services/verification_service.py`
- `backend/app/utils/validators.py`

**Note**: DHA API access may not be publicly available. Consider alternative:
- Use TPN (Tenant Profile Network) for tenant screening
- Use TransUnion for identity verification

---

### 2.3 Credit Bureau Integration

**Priority**: MEDIUM
**Effort**: Medium

**Options**:
- TPN (Tenant Profile Network) - https://www.tpn.co.za/
- TransUnion - https://www.transunion.co.za/
- Experian - https://www.experian.co.za/

**Tasks**:
- [ ] Choose credit bureau provider
- [ ] Sign up and get API access
- [ ] Implement credit check in `verification_service.py`
- [ ] Create application fee payment flow (R150-200)
- [ ] Store credit reports in database
- [ ] Display credit score and affordability to landlord
- [ ] Implement "no credit check without payment" rule

**Files to update**:
- `backend/app/services/verification_service.py`
- `backend/app/routers/verification.py`

**Revenue**: R150-200 per application (75% margin)

---

### 2.4 Digital Lease Generation

**Priority**: MEDIUM
**Effort**: Medium

**Tasks**:
- [ ] Create lease template (PDF)
- [ ] Implement PDF generation using ReportLab or WeasyPrint
- [ ] Add dynamic fields (tenant name, property, rent, dates)
- [ ] Generate lease PDF endpoint
- [ ] Store lease PDFs in cloud storage (S3/Google Cloud Storage)
- [ ] Send lease to tenant via email/WhatsApp
- [ ] Implement e-signature integration (optional: DocuSign/HelloSign)

**Files to update**:
- `backend/app/services/lease_service.py`
- `backend/app/routers/leases.py`

**Revenue**: R200 per lease generation

---

### 2.5 Variable DebiCheck Mandates (Ceiling Logic)

**Priority**: MEDIUM
**Effort**: Medium

**Tasks**:
- [ ] Upgrade DebiCheck integration to support variable mandates
- [ ] Implement ceiling amount logic (base rent + buffer)
- [ ] Validate collection amount against ceiling
- [ ] Handle ceiling exceeded scenarios
- [ ] Allow landlord to adjust ceiling (with tenant re-authorization)

**Files to update**:
- `backend/app/services/payment_service.py`
- `backend/app/routers/payments.py`

**Business Logic**:
- Base rent: R10,000
- Ceiling: R15,000 (allows R5,000 buffer for utilities)
- Monthly collections vary: R10,500 (Jan), R11,200 (Feb), etc.

---

### 2.6 WhatsApp Invoice Delivery

**Priority**: MEDIUM
**Effort**: Medium

**Options**:
- Twilio WhatsApp API - https://www.twilio.com/whatsapp
- Meta WhatsApp Business API - https://developers.facebook.com/docs/whatsapp

**Tasks**:
- [ ] Choose WhatsApp provider
- [ ] Set up WhatsApp Business account
- [ ] Get API credentials
- [ ] Implement invoice PDF generation
- [ ] Send invoice via WhatsApp 3 days before debit
- [ ] Include dispute button/link
- [ ] Track delivery and read receipts

**Files to update**:
- `backend/app/services/notification_service.py`
- `backend/app/routers/utilities.py`

**Message Template**:
```
Your rent invoice for March:
Rent: R10,000
Utilities: R1,200
Total: R11,200
Due: 1 March 2025

Download invoice: [link]
Dispute charges: [link]
```

---

## 🔲 Phase 3: Automation & Scale

**Goal**: Zero-touch billing and credit building
**Timeline**: 8-10 weeks
**Revenue Target**: 1,000+ units

### 3.1 OCR for Utility Bills (Statement Scraper)

**Priority**: MEDIUM
**Effort**: High

**OCR Options**:
1. **Tesseract** (Free, open-source) - https://github.com/tesseract-ocr/tesseract
2. **Google Cloud Vision** (Paid, accurate) - https://cloud.google.com/vision
3. **AWS Textract** (Paid, accurate) - https://aws.amazon.com/textract/

**Tasks**:
- [ ] Choose OCR engine
- [ ] Implement PDF to image conversion
- [ ] Extract text from utility bills
- [ ] Parse COJ bill format (Water, Refuse, Sewer, Rates)
- [ ] Parse STSS bill format
- [ ] Separate tenant costs from owner costs (exclude Rates)
- [ ] Handle bill variations and errors
- [ ] Implement confidence scoring
- [ ] Manual review queue for low confidence results
- [ ] Store parsed data in database

**Files to update**:
- `backend/app/services/ocr_service.py`
- `backend/app/routers/utilities.py`

**Email Forwarding**:
- Set up `bills@goodtenant.co.za` mailbox
- Implement email parsing (read attachments)
- Auto-trigger OCR on received PDFs

---

### 3.2 Automated Utility Billing

**Priority**: MEDIUM
**Effort**: Medium

**Tasks**:
- [ ] Create monthly billing job (Celery/Background task)
- [ ] Combine base rent + utility costs
- [ ] Generate tenant invoice PDF
- [ ] Send invoice via WhatsApp 3 days before debit
- [ ] Update DebiCheck collection amount
- [ ] Submit collection to Netcash
- [ ] Handle arrears (add to next month)

**Files to update**:
- `backend/app/services/notification_service.py`
- `backend/app/routers/utilities.py`
- Create: `backend/app/tasks/billing.py` (Celery tasks)

**Background Jobs**:
```bash
# Install Celery
uv pip install celery redis

# Set up Redis
docker run -d -p 6379:6379 redis

# Run Celery worker
uv run celery -A app.tasks worker --loglevel=info
```

---

### 3.3 Dispute Management System

**Priority**: LOW
**Effort**: Medium

**Tasks**:
- [ ] Create dispute submission form (tenant-facing)
- [ ] Implement 3-day dispute window
- [ ] Pause utility portion of DebiCheck on dispute
- [ ] Still collect base rent
- [ ] Notify landlord of dispute
- [ ] Create landlord dispute resolution UI
- [ ] Adjust invoice if dispute approved
- [ ] Resume full collection next month

**Files to update**:
- `backend/app/routers/utilities.py`
- Frontend (tenant + landlord UIs)

**Business Logic**:
- Tenant raises dispute on R5,000 water bill
- System pauses R5,000 utility charge
- Still collects R10,000 base rent on schedule
- Landlord reviews, adjusts to R2,000
- Next collection: R10,000 + R2,000 = R12,000

---

### 3.4 Tenant Credit Building

**Priority**: LOW
**Effort**: High

**Tasks**:
- [ ] Track tenant payment history
- [ ] Calculate on-time payment percentage
- [ ] Submit positive payment data to credit bureaus
- [ ] Create tenant "Good Tenant Score"
- [ ] Provide tenant with credit report download
- [ ] Implement rewards/benefits for good tenants (optional)

**Files to update**:
- `backend/app/services/verification_service.py`
- Create: `backend/app/services/credit_reporting_service.py`

**Value Proposition**: Helps tenants build credit by reporting rent payments.

---

### 3.5 Advanced Analytics & Reporting

**Priority**: LOW
**Effort**: Medium

**Tasks**:
- [ ] Revenue trend charts
- [ ] Collection rate over time
- [ ] Occupancy trends
- [ ] Tenant turnover analysis
- [ ] Maintenance cost tracking
- [ ] Export to Excel/CSV
- [ ] Generate landlord monthly reports (PDF)

**Files to update**:
- `backend/app/routers/dashboard.py`
- Frontend (charts and visualizations)

---

## 🔲 Frontend Development

**Priority**: HIGH (after Phase 1 backend is done)
**Effort**: High

### Framework Options

**Recommendation**: Next.js (React with SSR)

**Alternatives**:
- React + Vite + TypeScript
- Vue.js + Nuxt
- SvelteKit

### Setup

```bash
cd frontend

# Option 1: Next.js
npx create-next-app@latest . --typescript --tailwind --app

# Option 2: React + Vite
npm create vite@latest . -- --template react-ts

# Install dependencies
npm install
# or with uv-equivalent for Node.js
```

### Key Screens to Build

#### Landlord Portal
- [ ] Login/Register
- [ ] Dashboard (portfolio overview)
- [ ] Property management (CRUD)
- [ ] Tenant management
- [ ] Payment reconciliation (Living Ledger)
- [ ] Utility bill upload
- [ ] Invoice generation
- [ ] Lease generation
- [ ] Analytics & reports
- [ ] Settings

#### Tenant Portal
- [ ] Login
- [ ] View lease
- [ ] View payment history
- [ ] View invoices
- [ ] Raise disputes
- [ ] Update profile

#### Public Pages
- [ ] Landing page
- [ ] Pricing
- [ ] Features
- [ ] Contact

---

## 🔲 DevOps & Infrastructure

### 4.1 Deployment

**Options**:
- **Railway** - https://railway.app/ (Easy, affordable)
- **Render** - https://render.com/
- **DigitalOcean App Platform**
- **AWS (ECS/EC2)**
- **Google Cloud Run**

**Tasks**:
- [ ] Set up production database (PostgreSQL)
- [ ] Configure environment variables
- [ ] Set up CI/CD pipeline (GitHub Actions)
- [ ] Deploy backend API
- [ ] Deploy frontend
- [ ] Set up custom domain
- [ ] SSL certificates (Let's Encrypt)
- [ ] Set up monitoring (Sentry, LogRocket)

### 4.2 File Storage

**Options**:
- AWS S3
- Google Cloud Storage
- Cloudflare R2

**Use cases**:
- Tenant documents (ID, selfie)
- Utility bill PDFs
- Lease PDFs
- Invoice PDFs

### 4.3 Background Jobs

**Tasks**:
- [ ] Set up Celery + Redis
- [ ] Create monthly billing job
- [ ] Create DHA retry job
- [ ] Create notification job
- [ ] Set up Celery beat (scheduler)

### 4.4 Monitoring & Logging

**Tasks**:
- [ ] Set up error tracking (Sentry)
- [ ] Set up application monitoring (New Relic/DataDog)
- [ ] Set up log aggregation (Logtail, Papertrail)
- [ ] Create alerting for failed payments
- [ ] Monitor API uptime

---

## 🔲 Testing

### 5.1 Unit Tests

**Tasks**:
- [ ] Write tests for validators (`utils/validators.py`)
- [ ] Write tests for services
- [ ] Write tests for API endpoints
- [ ] Set up pytest configuration
- [ ] Aim for 80%+ code coverage

```bash
# Run tests
uv run pytest

# With coverage
uv run pytest --cov=app --cov-report=html
```

### 5.2 Integration Tests

**Tasks**:
- [ ] Test payment webhooks
- [ ] Test DebiCheck flow end-to-end
- [ ] Test tenant onboarding flow
- [ ] Test billing automation

### 5.3 Load Testing

**Tasks**:
- [ ] Test API performance under load
- [ ] Test webhook processing at scale
- [ ] Optimize database queries
- [ ] Add caching where needed (Redis)

---

## 🔲 Compliance & Legal

### 6.1 POPIA Compliance (South African Data Protection)

**Tasks**:
- [ ] Privacy policy
- [ ] Terms of service
- [ ] Cookie policy
- [ ] Data processing agreement (landlord-tenant)
- [ ] Consent forms for data collection
- [ ] Data retention policies
- [ ] Right to deletion implementation

### 6.2 Financial Compliance

**Tasks**:
- [ ] PCI DSS compliance (if handling card data)
- [ ] FICA compliance (identity verification)
- [ ] Record keeping for financial transactions
- [ ] Audit trail for all payments

---

## 🔲 Business Operations

### 7.1 Pricing & Billing

**Tasks**:
- [ ] Set up Stripe/PayStack for SaaS subscriptions
- [ ] Implement landlord subscription plans
- [ ] Monthly billing for landlords (per unit)
- [ ] Application fee processing (tenants)
- [ ] Collection fee processing (tenants)
- [ ] Usage-based billing

**Pricing Model** (at 1,000 units):
- Monthly SaaS: R50-90/unit (landlord pays)
- Application fee: R150-200 (tenant pays, once-off)
- Collection fee: R15-20 (tenant pays, monthly)
- Lease generation: R200 (landlord pays, once-off)

### 7.2 Customer Support

**Tasks**:
- [ ] Set up support email (support@goodtenant.co.za)
- [ ] Create FAQ/Help Center
- [ ] Set up ticketing system (Zendesk/Freshdesk)
- [ ] Create onboarding documentation
- [ ] Video tutorials

---

## 📝 Quick Start Checklist

When you're ready to start implementation:

### Week 1-2: Foundation
- [ ] Set up uv and install dependencies
- [ ] Add authentication submodule
- [ ] Set up database (PostgreSQL)
- [ ] Create all SQLAlchemy models
- [ ] Run first migration

### Week 3-4: Core Features
- [ ] Implement Stitch API integration
- [ ] Implement Netcash DebiCheck (fixed mandates)
- [ ] Build basic landlord dashboard
- [ ] Test payment flow end-to-end

### Week 5-6: Polish MVP
- [ ] Create frontend (Next.js)
- [ ] Build landlord portal
- [ ] Build tenant onboarding flow
- [ ] Deploy to staging environment
- [ ] User testing with 3-5 landlords

---

## 🎯 Success Metrics

### Phase 1 (MVP)
- 50 landlords onboarded
- 200 units under management
- 90%+ collection rate
- R70,000 monthly recurring revenue

### Phase 2 (Growth)
- 100 landlords
- 500 units
- Full automation (verification + billing)
- R200,000 MRR

### Phase 3 (Scale)
- 200+ landlords
- 1,000+ units
- Zero-touch operations
- R500,000+ MRR

---

## 📚 Resources

### Documentation
- **FastAPI**: https://fastapi.tiangolo.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **Pydantic**: https://docs.pydantic.dev/
- **Alembic**: https://alembic.sqlalchemy.org/
- **uv**: https://github.com/astral-sh/uv

### South African APIs
- **Stitch**: https://stitch.money/docs
- **Netcash DebiCheck**: https://netcash.co.za/debicheck
- **TPN (Tenant screening)**: https://www.tpn.co.za/
- **TransUnion**: https://www.transunion.co.za/

### Tools
- **Database**: PostgreSQL
- **Background Jobs**: Celery + Redis
- **File Storage**: AWS S3 / Cloudflare R2
- **Email**: SendGrid / AWS SES
- **WhatsApp**: Twilio / Meta WhatsApp Business
- **OCR**: Tesseract / Google Vision / AWS Textract
- **Monitoring**: Sentry + DataDog

---

## 🚀 Getting Started Today

1. **Set up development environment**:
```bash
cd backend
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

2. **Configure environment**:
```bash
cp .env.example .env
# Edit .env with your settings
```

3. **Run the server**:
```bash
uv run uvicorn app.main:app --reload
```

4. **Access API docs**: http://localhost:8000/api/docs

5. **Start with Phase 1.1** (Authentication) or **Phase 1.2** (Database Setup)

---

**Last Updated**: 2025-12-14
**Version**: 1.0.0
