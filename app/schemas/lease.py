"""
Lease schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LeaseBase(BaseModel):
    property_id: str
    tenant_id: str
    start_date: str  # YYYY-MM-DD
    end_date: str  # YYYY-MM-DD
    monthly_rent: float
    deposit_amount: float


class LeaseCreate(LeaseBase):
    pass


class LeaseUpdate(BaseModel):
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    monthly_rent: Optional[float] = None
    status: Optional[str] = None


class LeaseResponse(LeaseBase):
    id: str
    status: str  # draft, active, expired, terminated
    pdf_url: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
