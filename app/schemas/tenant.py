"""
Tenant schemas
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class TenantBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    id_number: Optional[str] = None


class TenantCreate(TenantBase):
    pass


class TenantUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None


class TenantResponse(TenantBase):
    id: str
    status: str  # pending_verification, verified, active, inactive
    created_at: datetime

    class Config:
        from_attributes = True


class TenantOnboarding(BaseModel):
    tenant_id: str
    property_id: str
    lease_start_date: str
    monthly_rent: float
