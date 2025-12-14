"""
Landlord schemas
"""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class LandlordBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    company_name: Optional[str] = None


class LandlordCreate(LandlordBase):
    pass


class LandlordResponse(LandlordBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


class PropertyBase(BaseModel):
    address: str
    type: str  # apartment, house, townhouse, etc.
    bedrooms: int
    bathrooms: float
    rent_amount: float
    deposit_amount: Optional[float] = None


class PropertyCreate(PropertyBase):
    pass


class PropertyResponse(PropertyBase):
    id: str
    landlord_id: str
    status: str  # available, occupied, maintenance
    created_at: datetime

    class Config:
        from_attributes = True
