"""
Utility billing schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UtilityBillCreate(BaseModel):
    property_id: str
    billing_period: str  # YYYY-MM
    water: float
    refuse: float
    sewer: float
    electricity: Optional[float] = 0.0


class UtilityBillResponse(UtilityBillCreate):
    id: str
    total: float
    status: str  # uploaded, processing, processed, disputed
    created_at: datetime

    class Config:
        from_attributes = True


class UtilityInvoiceResponse(BaseModel):
    invoice_id: str
    tenant_id: str
    month: str
    base_rent: float
    utilities: float
    total: float
    due_date: str
    pdf_url: Optional[str]
    sent_via_whatsapp: bool

    class Config:
        from_attributes = True


class BillDisputeCreate(BaseModel):
    bill_id: str
    tenant_id: str
    reason: str
    disputed_amount: float


class BillDisputeResponse(BillDisputeCreate):
    id: str
    status: str  # pending_review, under_investigation, resolved, rejected
    created_at: datetime

    class Config:
        from_attributes = True
