"""
Notification service - Handles WhatsApp and email notifications
"""
from app.config import settings


class NotificationService:
    """
    Handles notifications:
    - WhatsApp invoice delivery
    - Email notifications
    - SMS alerts
    """

    def __init__(self):
        self.whatsapp_api_key = settings.WHATSAPP_API_KEY
        self.smtp_config = {
            "host": settings.SMTP_HOST,
            "port": settings.SMTP_PORT,
            "user": settings.SMTP_USER,
            "password": settings.SMTP_PASSWORD
        }

    async def send_whatsapp_invoice(
        self,
        phone_number: str,
        invoice_pdf_url: str,
        amount: float,
        due_date: str
    ):
        """
        Send invoice via WhatsApp
        "Rent R10k + Feb Utilities R1,200 = Total R11,200 to be debited on 1 March"
        TODO: Integrate with WhatsApp Business API
        """
        # Dummy implementation
        message = (
            f"Your rent invoice for {due_date}:\n"
            f"Total: R{amount:,.2f}\n"
            f"Due: {due_date}\n"
            f"Download: {invoice_pdf_url}"
        )

        return {
            "status": "sent",
            "message_id": "wa_msg_123",
            "phone": phone_number
        }

    async def send_email(
        self,
        to_email: str,
        subject: str,
        body: str,
        attachments: list = None
    ):
        """
        Send email notification
        TODO: Implement SMTP email sending
        """
        # Dummy implementation
        return {
            "status": "sent",
            "message_id": "email_123",
            "to": to_email
        }

    async def send_payment_confirmation(
        self,
        tenant_email: str,
        tenant_phone: str,
        amount: float,
        payment_date: str
    ):
        """
        Send payment confirmation to tenant
        """
        # Dummy implementation
        return {
            "email_sent": True,
            "whatsapp_sent": True
        }

    async def notify_landlord_payment_received(
        self,
        landlord_email: str,
        tenant_name: str,
        property_address: str,
        amount: float
    ):
        """
        Notify landlord of payment received (Living Ledger update)
        """
        # Dummy implementation
        return {
            "status": "sent",
            "channel": "email"
        }


# Singleton instance
notification_service = NotificationService()
