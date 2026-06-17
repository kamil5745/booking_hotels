from fastapi import APIRouter

from app.bookings.dao import BookingDAO
from app.bookings.schemas import SBooking

router = APIRouter(
    prefix='/bookings',
    tags=['Бронирование']
)

@router.get('')
async def get_bookings() -> list[SBooking]:
    return await BookingDAO.find_all()  # type: ignore

@router.post('')
def add_booking(booking: SBooking):
    pass

@router.get('/{booking_id}')
def get_booking(booking_id: int):
    pass