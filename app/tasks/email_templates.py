from email.message import EmailMessage
from app.config import settings
from pydantic import EmailStr

def create_booking_confirmation_templates(
    bookings: dict,
    email_to: EmailStr
):
    email = EmailMessage()

    email["Subject"] = "Подтверждение бронирования"
    email["From"] = settings.SMTP_USER
    email["To"] = email_to

    email.set_content(
        f"""
            <h1>Подтвердите бронирование</h1>
            Вы забронировали отель с {bookings['date_from']} по {bookings['date_to']}
        """,
        subtype="html" 
    )

    return email