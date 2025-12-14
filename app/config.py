"""
Application configuration and environment variables
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # App Config
    APP_NAME: str = "Good Tenant Engine"
    DEBUG: bool = True
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Database
    DATABASE_URL: str = "sqlite:///./vouch.db"  # Default to SQLite for development

    # Security
    SECRET_KEY: str = "change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Payment APIs
    STITCH_API_KEY: str = ""
    STITCH_API_URL: str = "https://api.stitch.money"
    PEACH_API_KEY: str = ""
    PEACH_API_URL: str = "https://api.peachpayments.com"

    # DebiCheck (Netcash)
    NETCASH_SERVICE_KEY: str = ""
    NETCASH_API_URL: str = "https://api.netcash.co.za"
    DEBICHECK_MAX_CEILING: float = 15000.00  # Default ceiling for variable mandates

    # Verification Services
    SMILE_ID_API_KEY: str = ""
    SMILE_ID_PARTNER_ID: str = ""
    SMILE_ID_API_URL: str = "https://api.smileidentity.com"

    # DHA (Home Affairs) Integration
    DHA_API_KEY: str = ""
    DHA_API_URL: str = ""

    # OCR Service (for utility bills)
    OCR_ENGINE: str = "tesseract"  # Options: tesseract, google-vision, aws-textract
    GOOGLE_VISION_API_KEY: str = ""
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""

    # Notifications
    WHATSAPP_API_KEY: str = ""
    WHATSAPP_PHONE_NUMBER: str = ""
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = "noreply@goodtenant.co.za"

    # Billing
    UTILITY_EMAIL_INBOX: str = "bills@goodtenant.co.za"
    DISPUTE_WINDOW_DAYS: int = 3

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
