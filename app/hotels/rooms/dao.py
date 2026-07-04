from datetime import date

from app.dao.base import BaseDAO
from app.hotels.rooms.models import Rooms
from app.bookings.models import Bookings
from app.database import async_session_maker


from sqlalchemy import RowMapping, and_, select, func
from collections.abc import Mapping, Sequence
from typing import Any

class RoomDAO(BaseDAO):
    model = Rooms

    @classmethod
    async def find_all(
        cls,
        hotel_id: int,
        date_from: date,
        date_to: date,
        ):
        async with async_session_maker() as session:
            total_days = (date_to - date_from).days

            query = (
                select(
                    Rooms.id,
                    Rooms.hotel_id,
                    Rooms.name,
                    Rooms.description,
                    Rooms.services,
                    Rooms.price,
                    Rooms.quantity,
                    Rooms.image_id,
                    (Rooms.price * total_days).label("total_cost"),
                    (Rooms.quantity - func.count(Bookings.id)).label("rooms_left"),
                )
                .select_from(Rooms)
                .join(
                    Bookings,
                    and_(
                        Bookings.room_id == Rooms.id,
                        Bookings.date_from < date_to,
                        Bookings.date_to > date_from,
                    ),
                    isouter=True,
                )
                .where(Rooms.hotel_id == hotel_id)
                .group_by(
                    Rooms.id,
                    Rooms.hotel_id,
                    Rooms.name,
                    Rooms.description,
                    Rooms.services,
                    Rooms.price,
                    Rooms.quantity,
                    Rooms.image_id,
                )
            )

            result = await session.execute(query)
            return result.mappings().all()
