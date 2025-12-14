"""
Payment schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class PaymentBase(BaseModel):
    tenant_id: str
    amount: float
    type: str  # debicheck, eft, cash


class PaymentResponse(PaymentBase):
    id: str
    status: str  # pending, completed, failed
    payment_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class VirtualAccountResponse(BaseModel):
    tenant_id: str
    account_number: str
    bank: str
    reference: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class DebiCheckMandateCreate(BaseModel):
    tenant_id: str
    base_amount: float = Field(..., description="Base rent amount")
    ceiling_amount: float = Field(..., description="Maximum amount (base + utilities buffer)")
    bank_account_number: str
    bank_name: str


class DebiCheckMandateResponse(BaseModel):
    mandate_id: str
    tenant_id: str
    base_amount: float
    ceiling_amount: float
    status: str  # pending_authorization, active, cancelled
    created_at: datetime

    class Config:
        from_attributes = True


class CollectionRequest(BaseModel):
    tenant_id: str
    amount: float = Field(..., description="Amount to collect (must be under ceiling)")
    collection_date: str = Field(..., description="Date to run collection (YYYY-MM-DD)")
    description: Optional[str] = "Monthly rent + utilities"


class CollectionResponse(BaseModel):
    collection_id: str
    tenant_id: str
    amount: float
    status: str  # pending, processing, completed, failed
    scheduled_date: str
    created_at: datetime

    class Config:
        from_attributes = True
