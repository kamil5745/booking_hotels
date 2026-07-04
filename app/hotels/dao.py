from datetime import date

from app.bookings.models import Bookings
from app.dao.base import BaseDAO
from app.hotels.models import Hotels
from app.database import async_session_maker
from sqlalchemy import and_, func, select

from app.hotels.rooms.models import Rooms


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
            query = (
                select(
                    Hotels.id,
                    Hotels.name,
                    Hotels.location,
                    Hotels.services,
                    Hotels.rooms_quantity,
                    Hotels.image_id,
                    (Hotels.rooms_quantity - func.count(Bookings.id)).label("rooms_left"),
                )
                .select_from(Hotels)
                .join(
                    Rooms,
                    Hotels.id == Rooms.hotel_id,
                    isouter=True,
                )
                .join(
                    Bookings,
                    and_(
                        Bookings.room_id == Rooms.id,
                        Bookings.date_from < date_to,
                        Bookings.date_to > date_from,
                    ),
                    isouter=True,
                )
                .filter(Hotels.location.contains(location))
                .group_by(
                    Hotels.id,
                    Hotels.name,
                    Hotels.location,
                    Hotels.services,
                    Hotels.rooms_quantity,
                    Hotels.image_id,
                )
                .having((Hotels.rooms_quantity - func.count(Bookings.id)) > 0)
            )
            result = await session.execute(query)
            return result.mappings().all()