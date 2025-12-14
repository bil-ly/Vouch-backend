"""
Utility billing endpoints
Core Feature C: The "Statement Scraper" (Billing Automation)
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from typing import List
from app.dependencies import get_db
from app.schemas.utility import (
    UtilityBillCreate,
    UtilityBillResponse,
    UtilityInvoiceResponse,
    BillDisputeCreate,
    BillDisputeResponse
)

router = APIRouter()


@router.post("/bills/upload")
async def upload_utility_bill(
    property_id: str,
    file: UploadFile = File(...),
    db=Depends(get_db)
):
    """
    Upload utility bill PDF (COJ/STSS)
    - Landlord forwards bill to bills@your-app.co.za or uploads directly
    - OCR extracts Water/Refuse/Sewer (tenant costs)
    - Ignores Property Rates (owner cost)
    - Adds amounts to next DebiCheck instruction
    TODO: Implement OCR processing with Tesseract/Google Vision
    """
    return {
        "status": "uploaded",
        "bill_id": "bill_123",
        "property_id": property_id,
        "filename": file.filename,
        "processing_status": "queued_for_ocr"
    }


@router.post("/bills/parse")
async def parse_utility_bill(
    bill_id: str,
    db=Depends(get_db)
):
    """
    Manually trigger OCR parsing of uploaded bill
    TODO: Implement OCR extraction logic
    """
    return {
        "bill_id": bill_id,
        "parsed_data": {
            "water": 450.00,
            "refuse": 250.00,
            "sewer": 300.00,
            "total_tenant_portion": 1000.00,
            "property_rates": 1500.00  # Excluded from tenant invoice
        },
        "confidence": 0.95
    }


@router.get("/bills/{property_id}", response_model=List[UtilityBillResponse])
async def get_property_utility_bills(
    property_id: str,
    skip: int = 0,
    limit: int = 12,
    db=Depends(get_db)
):
    """
    Get utility bills for a property
    TODO: Implement bill history query
    """
    return []


@router.get("/bills/{bill_id}", response_model=UtilityBillResponse)
async def get_utility_bill(
    bill_id: str,
    db=Depends(get_db)
):
    """
    Get specific utility bill details
    TODO: Implement bill retrieval
    """
    return {
        "id": bill_id,
        "property_id": "property_123",
        "billing_period": "2025-01",
        "water": 450.00,
        "refuse": 250.00,
        "sewer": 300.00,
        "electricity": 0.00,
        "total": 1000.00,
        "status": "processed",
        "created_at": "2025-01-15T00:00:00Z"
    }


@router.post("/invoices/generate")
async def generate_tenant_invoice(
    tenant_id: str,
    month: str,  # Format: YYYY-MM
    db=Depends(get_db)
):
    """
    Generate tenant invoice (Rent + Utilities)
    - Combines base rent with utility costs
    - Sends invoice PDF via WhatsApp 3 days before debit
    - "Rent R10k + Feb Utilities R1,200 = Total R11,200"
    TODO: Implement invoice generation and WhatsApp delivery
    """
    return {
        "invoice_id": "invoice_123",
        "tenant_id": tenant_id,
        "month": month,
        "base_rent": 10000.00,
        "utilities": 1200.00,
        "total": 11200.00,
        "due_date": "2025-03-01",
        "pdf_url": "https://storage.example.com/invoices/invoice_123.pdf",
        "sent_via_whatsapp": True
    }


@router.get("/invoices/{tenant_id}")
async def get_tenant_invoices(
    tenant_id: str,
    skip: int = 0,
    limit: int = 12,
    db=Depends(get_db)
):
    """
    Get all invoices for a tenant
    TODO: Implement invoice history query
    """
    return []


@router.post("/disputes", response_model=BillDisputeResponse)
async def create_bill_dispute(
    dispute: BillDisputeCreate,
    db=Depends(get_db)
):
    """
    Tenant raises a dispute on utility charges
    - Dispute Window: 3 days before debit
    - Pauses utility portion of DebiCheck
    - Still collects base rent
    TODO: Implement dispute workflow
    """
    return {
        "id": "dispute_123",
        "bill_id": dispute.bill_id,
        "tenant_id": dispute.tenant_id,
        "reason": dispute.reason,
        "disputed_amount": dispute.disputed_amount,
        "status": "pending_review",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.get("/disputes/{dispute_id}", response_model=BillDisputeResponse)
async def get_dispute(
    dispute_id: str,
    db=Depends(get_db)
):
    """
    Get dispute details
    TODO: Implement dispute retrieval
    """
    return {
        "id": dispute_id,
        "bill_id": "bill_123",
        "tenant_id": "tenant_123",
        "reason": "Water usage seems incorrect",
        "disputed_amount": 450.00,
        "status": "pending_review",
        "created_at": "2025-12-14T00:00:00Z"
    }


@router.put("/disputes/{dispute_id}/resolve")
async def resolve_dispute(
    dispute_id: str,
    resolution: str,
    adjusted_amount: float = None,
    db=Depends(get_db)
):
    """
    Resolve a utility bill dispute
    TODO: Implement dispute resolution
    """
    return {
        "dispute_id": dispute_id,
        "status": "resolved",
        "resolution": resolution,
        "adjusted_amount": adjusted_amount
    }
