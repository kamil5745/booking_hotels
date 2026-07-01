from datetime import date

from app.dao.base import BaseDAO
from app.hotels.models import Hotels
from app.database import async_session_maker
from sqlalchemy import select


class HotelDAO(BaseDAO):
    model = Hotels

    @classmethod
    async def find_all(
        cls,
        location: str,
        date_from: date,
        date_to: date
        ):
        async with async_session_maker() as session:
            ...