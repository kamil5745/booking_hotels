import asyncio
from datetime import date, datetime, timedelta

from fastapi import APIRouter, Depends, Query, Request, status
from fastapi_cache.decorator import cache
from pydantic import parse_obj_as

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
@cache(expire=20)
async def get_hotels_by_location_and_time(
    location: str,
    date_from: date = Query(..., description=f"Например, {datetime.now().date()}"),
    date_to: date = Query(..., description=f"Например, {(datetime.now() + timedelta(days=14)).date()}"),
):
    if date_from >= date_to:
        raise IncorrectBookingDatesException()
    await asyncio.sleep(3)
    hotels = await HotelDAO.find_all(location, date_from, date_to)
    hotels_json = parse_obj_as(list[SHotel], hotels)
    return hotels_json # type: ignore