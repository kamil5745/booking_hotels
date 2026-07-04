from datetime import date

from fastapi import APIRouter

from app.exceptions import IncorrectBookingDatesException
from app.hotels.rooms.dao import RoomDAO
from app.hotels.rooms.schemas import SRoom


router = APIRouter(
    prefix="/hotels",
    tags=["Отели & Комнаты"],
)

@router.get(
    "/{hotel_id}/rooms",
    response_model = list[SRoom])
async def get_rooms(
    hotel_id: int,
    date_from: date,
    date_to: date,
    ):
    if date_from >= date_to:
        raise IncorrectBookingDatesException()
    rooms = await RoomDAO.find_all(hotel_id, date_from, date_to)
    return rooms
