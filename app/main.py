"""
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import tenants, landlords, payments, utilities, leases, verification, dashboard
from app.config import settings

app = FastAPI(
    title="Good Tenant Engine API",
    description="Automated trust & collections layer for South African private landlords",
    version="0.1.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tenants.router, prefix="/api/v1/tenants", tags=["Tenants"])
app.include_router(landlords.router, prefix="/api/v1/landlords", tags=["Landlords"])
app.include_router(payments.router, prefix="/api/v1/payments", tags=["Payments"])
app.include_router(utilities.router, prefix="/api/v1/utilities", tags=["Utilities"])
app.include_router(leases.router, prefix="/api/v1/leases", tags=["Leases"])
app.include_router(verification.router, prefix="/api/v1/verification", tags=["Verification"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "Good Tenant Engine API",
        "version": "0.1.0"
    }


@app.get("/api/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "database": "connected",  # TODO: Implement actual DB check
        "external_services": {
            "stitch_api": "unknown",  # TODO: Implement actual service checks
            "netcash": "unknown",
            "smile_id": "unknown"
        }
    }
