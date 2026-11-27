import smtplib
import ssl
from email.message import EmailMessage

from fastapi import HTTPException, status

from app.config.settings import settings
from app.models.emailmodel import EmailRequest


def send_email(request: EmailRequest) -> None:
    if not settings.email or not settings.passcode:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Email service is not configured",
        )

    try:
        message = EmailMessage()
        message["Subject"] = request.subject
        message["From"] = settings.email
        message["To"] = str(request.recipient)
        message.set_content(request.body)

        with smtplib.SMTP("smtp.gmail.com", 587, timeout=10) as connection:
            connection.starttls(context=ssl.create_default_context())
            connection.login(user=settings.email, password=settings.passcode)
            connection.send_message(message)
    except (smtplib.SMTPException, OSError) as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Email delivery failed",
        ) from exc
