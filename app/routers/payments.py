"""
Payment and reconciliation endpoints
Core Feature A: The "Living Ledger" (Automated Reconciliation)
Core Feature B: The "Locked" Collection (DebiCheck)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.dependencies import get_db

# Auth dependencies will be imported from auth submodule when ready
# from auth import get_current_user
from app.schemas.payment import (
    PaymentResponse,
    VirtualAccountResponse,
    DebiCheckMandateCreate,
    DebiCheckMandateResponse,
    CollectionRequest,
    CollectionResponse
)

router = APIRouter()


@router.post("/virtual-account/{tenant_id}", response_model=VirtualAccountResponse)
async def create_virtual_account(
    tenant_id: str,
    db=Depends(get_db)
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Generate a unique Virtual Account Number for a tenant (Stitch/Peach API)
    This enables the "Living Ledger" - instant payment reconciliation
    TODO: Integrate with Stitch or Peach Payments API
    """
    return {
        "tenant_id": tenant_id,
        "account_number": "VA123456789",
        "bank": "FNB",
        "reference": f"RENT-{tenant_id}",
        "status": "active",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.get("/virtual-account/{tenant_id}", response_model=VirtualAccountResponse)
async def get_virtual_account(
    tenant_id: str,
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get tenant's virtual account details
    TODO: Implement virtual account retrieval
    """
    return {
        "tenant_id": tenant_id,
        "account_number": "VA123456789",
        "bank": "FNB",
        "reference": f"RENT-{tenant_id}",
        "status": "active",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.post("/webhook/payment-received")
async def payment_webhook(
    payload: dict,
    db=Depends(get_db)
):
    """
    Webhook endpoint for instant payment notifications from Stitch/Peach
    Fires when bank processes credit to virtual account
    Updates dashboard to "PAID" status instantly
    TODO: Implement webhook signature verification and payment processing
    """
    return {
        "status": "received",
        "payment_id": "payment_123",
        "message": "Payment webhook processed successfully"
    }


@router.get("/reconciliation/{property_id}")
async def get_payment_reconciliation(
    property_id: str,
    month: str,  # Format: YYYY-MM
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get payment reconciliation for a property for a given month
    Shows which tenants have paid and which haven't
    TODO: Implement reconciliation logic
    """
    return {
        "property_id": property_id,
        "month": month,
        "total_expected": 0.0,
        "total_received": 0.0,
        "tenants": []
    }


@router.post("/debicheck/mandate", response_model=DebiCheckMandateResponse)
async def create_debicheck_mandate(
    mandate: DebiCheckMandateCreate,
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Create a Variable DebiCheck mandate with a ceiling
    Core Feature B: The "Locked" Collection
    - Tenant authorizes mandate with maximum ceiling (e.g., R15,000)
    - Monthly collections under ceiling auto-approve
    - Tenant cannot reverse payments
    TODO: Integrate with Netcash DebiCheck API
    """
    return {
        "mandate_id": "mandate_123",
        "tenant_id": mandate.tenant_id,
        "base_amount": mandate.base_amount,
        "ceiling_amount": mandate.ceiling_amount,
        "status": "pending_authorization",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.get("/debicheck/mandate/{tenant_id}", response_model=DebiCheckMandateResponse)
async def get_debicheck_mandate(
    tenant_id: str,
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get tenant's DebiCheck mandate status
    TODO: Implement mandate retrieval
    """
    return {
        "mandate_id": "mandate_123",
        "tenant_id": tenant_id,
        "base_amount": 10000.00,
        "ceiling_amount": 15000.00,
        "status": "active",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.post("/debicheck/collect", response_model=CollectionResponse)
async def initiate_debicheck_collection(
    collection: CollectionRequest,
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Initiate a DebiCheck collection
    - Amount must be under mandate ceiling
    - Auto-approves without tenant interaction
    - Cannot be reversed by tenant
    TODO: Integrate with Netcash collection API
    """
    return {
        "collection_id": "collection_123",
        "tenant_id": collection.tenant_id,
        "amount": collection.amount,
        "status": "pending",
        "scheduled_date": collection.collection_date,
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.get("/history/{tenant_id}", response_model=List[PaymentResponse])
async def get_payment_history(
    tenant_id: str,
    skip: int = 0,
    limit: int = 100,
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get payment history for a tenant
    TODO: Implement payment history query
    """
    return []


@router.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment_details(
    payment_id: str,
    db=Depends(get_db),
    # current_user=Depends(get_current_user)  # Add when auth submodule is ready
):
    """
    Get details of a specific payment
    TODO: Implement payment retrieval
    """
    return {
        "id": payment_id,
        "tenant_id": "tenant_123",
        "amount": 10500.00,
        "type": "debicheck",
        "status": "completed",
        "payment_date": "2025-12-01T00:00:00Z",
        "created_at": "2025-12-01T00:00:00Z"
    }
