"""
Tenant management endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from typing import List
from app.dependencies import get_db
from app.schemas.tenant import TenantCreate, TenantResponse, TenantUpdate, TenantOnboarding

# Auth dependencies will be imported from auth submodule when ready
# from auth import get_current_user

router = APIRouter()


@router.post("/", response_model=TenantResponse, status_code=status.HTTP_201_CREATED)
async def create_tenant(
    tenant: TenantCreate,
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Create a new tenant profile
    TODO: Implement actual tenant creation logic
    """
    return {
        "id": "tenant_123",
        "first_name": tenant.first_name,
        "last_name": tenant.last_name,
        "email": tenant.email,
        "phone": tenant.phone,
        "status": "pending_verification",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.get("/{tenant_id}", response_model=TenantResponse)
async def get_tenant(
    tenant_id: str,
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get tenant details by ID
    TODO: Implement actual database query
    """
    return {
        "id": tenant_id,
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "phone": "+27821234567",
        "status": "verified",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.get("/", response_model=List[TenantResponse])
async def list_tenants(
    skip: int = 0,
    limit: int = 100,
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    List all tenants (with pagination)
    TODO: Implement actual database query with pagination
    """
    return []


@router.put("/{tenant_id}", response_model=TenantResponse)
async def update_tenant(
    tenant_id: str,
    tenant: TenantUpdate,
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Update tenant information
    TODO: Implement actual update logic
    """
    return {
        "id": tenant_id,
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "phone": "+27821234567",
        "status": "verified",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.post("/onboarding", status_code=status.HTTP_200_OK)
async def onboard_tenant(
    onboarding_data: TenantOnboarding,
    db=Depends(get_db)
):
    """
    Start tenant onboarding process
    - Uploads ID document and selfie
    - Triggers verification via SmileID/DHA
    - Sets up DebiCheck mandate
    - Generates virtual account number
    TODO: Implement full onboarding workflow
    """
    return {
        "status": "onboarding_initiated",
        "tenant_id": "tenant_123",
        "next_steps": [
            "upload_id_document",
            "upload_selfie",
            "verify_identity",
            "setup_debicheck_mandate",
            "generate_virtual_account"
        ]
    }


@router.post("/{tenant_id}/documents/upload")
async def upload_tenant_document(
    tenant_id: str,
    document_type: str,
    file: UploadFile = File(...),
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Upload tenant documents (ID, proof of income, etc.)
    TODO: Implement file storage and OCR processing
    """
    return {
        "status": "uploaded",
        "document_id": "doc_123",
        "document_type": document_type,
        "filename": file.filename
    }


@router.get("/{tenant_id}/payment-history")
async def get_tenant_payment_history(
    tenant_id: str,
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get tenant's payment history
    TODO: Implement actual payment history query
    """
    return {
        "tenant_id": tenant_id,
        "payments": []
    }
