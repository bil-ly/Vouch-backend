"""
Verification schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class VerificationRequest(BaseModel):
    tenant_id: str
    id_number: str
    selfie_image_id: Optional[str] = None
    id_document_id: Optional[str] = None


class VerificationResponse(BaseModel):
    tenant_id: str
    status: str  # pending, verified, failed, provisional
    confidence_score: float
    dha_verified: bool
    verification_date: datetime

    class Config:
        from_attributes = True


class CreditCheckResponse(BaseModel):
    tenant_id: str
    credit_score: int
    affordability_assessment: str  # approved, declined, conditional
    recommended_rent_ceiling: float
    risk_rating: str  # low, medium, high
    report_url: Optional[str]
    checked_at: datetime

    class Config:
        from_attributes = True
