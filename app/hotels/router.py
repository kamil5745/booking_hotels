from datetime import date, datetime, timedelta

from fastapi import APIRouter, Depends, Query, Request, status


from app.exceptions import IncorrectBookingDatesException
from app.hotels.dao import HotelDAO
from app.hotels.schemas import SHotel, SHotelDetail


router = APIRouter(
    prefix='/hotels',
    tags=['Отели & Комнаты']
)

@router.get('/id/{hotel_id}', response_model=SHotelDetail)
async def get_hotel_by_id(hotel_id: int):
    hotel = await HotelDAO.find_by_id(hotel_id)
    return hotel

@router.get("/{location}")
async def get_hotels_by_location_and_time(
    location: str,
    date_from: date = Query(..., description=f"Например, {datetime.now().date()}"),
    date_to: date = Query(..., description=f"Например, {(datetime.now() + timedelta(days=14)).date()}"),
) -> list[SHotel]:
    if date_from >= date_to:
        raise IncorrectBookingDatesException()
    hotels = await HotelDAO.find_all(location, date_from, date_to)
    return hotels # type: ignore