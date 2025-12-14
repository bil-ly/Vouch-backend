"""
Tenant verification endpoints
SmileID + DHA Integration
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from app.dependencies import get_db
from app.schemas.verification import (
    VerificationRequest,
    VerificationResponse,
    CreditCheckResponse
)

router = APIRouter()


@router.post("/identity", response_model=VerificationResponse)
async def verify_tenant_identity(
    verification: VerificationRequest,
    db=Depends(get_db)
):
    """
    Verify tenant identity using SmileID
    - Selfie + ID document
    - Biometric matching
    - DHA cross-reference
    Fallback: If DHA is offline, accept provisionally and flag for retry
    TODO: Integrate with SmileID API
    """
    return {
        "tenant_id": verification.tenant_id,
        "status": "verified",
        "confidence_score": 0.95,
        "dha_verified": True,
        "verification_date": "2025-12-14T00:00:00Z"
    }


@router.post("/identity/selfie")
async def upload_verification_selfie(
    tenant_id: str,
    file: UploadFile = File(...),
    db=Depends(get_db)
):
    """
    Upload tenant selfie for biometric verification
    TODO: Implement selfie upload and SmileID processing
    """
    return {
        "tenant_id": tenant_id,
        "status": "uploaded",
        "selfie_id": "selfie_123"
    }


@router.post("/identity/id-document")
async def upload_id_document(
    tenant_id: str,
    file: UploadFile = File(...),
    db=Depends(get_db)
):
    """
    Upload tenant ID document
    - OCR extraction of ID number, names, dates
    - Image quality validation
    TODO: Implement ID upload and OCR processing
    """
    return {
        "tenant_id": tenant_id,
        "status": "uploaded",
        "document_id": "doc_123",
        "extracted_data": {
            "id_number": "9001015800080",
            "first_name": "John",
            "last_name": "Doe",
            "date_of_birth": "1990-01-01"
        }
    }


@router.get("/identity/{tenant_id}", response_model=VerificationResponse)
async def get_verification_status(
    tenant_id: str,
    db=Depends(get_db)
):
    """
    Get tenant's verification status
    TODO: Implement verification status retrieval
    """
    return {
        "tenant_id": tenant_id,
        "status": "verified",
        "confidence_score": 0.95,
        "dha_verified": True,
        "verification_date": "2025-12-14T00:00:00Z"
    }


@router.post("/credit-check/{tenant_id}", response_model=CreditCheckResponse)
async def run_credit_check(
    tenant_id: str,
    db=Depends(get_db)
):
    """
    Run credit check on tenant (TPN/TransUnion)
    Revenue: R150-R200 per application (paid by tenant)
    TODO: Integrate with TPN or credit bureau API
    """
    return {
        "tenant_id": tenant_id,
        "credit_score": 650,
        "affordability_assessment": "approved",
        "recommended_rent_ceiling": 12000.00,
        "risk_rating": "medium",
        "report_url": "https://storage.example.com/credit-reports/tenant_123.pdf",
        "checked_at": "2025-12-14T00:00:00Z"
    }


@router.post("/application-fee/{tenant_id}")
async def charge_application_fee(
    tenant_id: str,
    db=Depends(get_db)
):
    """
    Charge tenant application fee (R150-R200)
    - Covers identity verification + credit check
    - Standard market practice
    - 75% margin (cost ~R40)
    TODO: Implement payment processing for application fee
    """
    return {
        "tenant_id": tenant_id,
        "fee_amount": 200.00,
        "payment_status": "pending",
        "payment_url": "https://pay.example.com/application/tenant_123"
    }
