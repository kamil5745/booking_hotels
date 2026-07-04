from datetime import date

from fastapi import APIRouter, Depends, Request, status


from app.exceptions import IncorrectBookingDatesException
from app.hotels.dao import HotelDAO
from app.hotels.schemas import SHotel


router = APIRouter(
    prefix='/hotels',
    tags=['Отели & Комнаты']
)

@router.get('/{location}', response_model = list[SHotel])
async def get_hotels(
    location: str,
    date_from: date,
    date_to: date,
):
    if date_from >= date_to:
        raise IncorrectBookingDatesException()
    else:
        hotels = await HotelDAO.find_all(location=location, date_from=date_from, date_to=date_to)
        return hotels