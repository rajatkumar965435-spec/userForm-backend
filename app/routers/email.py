from fastapi import APIRouter, Depends
from app.dependencies import require_api_key
from app.models.emailmodel import EmailRequest
from app.services.email_service import send_email

router = APIRouter(tags=["email"])


@router.post("/send-email", dependencies=[Depends(require_api_key)])
def send_mail_api(request: EmailRequest) -> dict[str, str]:
    send_email(request)
    return {
        "status": "success",
        "message": f"Email sent to {request.recipient}",
    }
