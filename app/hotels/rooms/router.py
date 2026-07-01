from datetime import date

from fastapi import APIRouter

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
    rooms = await RoomDAO.find_all_by_hotel(hotel_id, date_from, date_to)
    return rooms
