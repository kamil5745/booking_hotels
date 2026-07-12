from datetime import date

from app.bookings.models import Bookings
from app.dao.base import BaseDAO
from app.hotels.rooms.models import Rooms
from app.database import async_session_maker
from app.logger import logger

from sqlalchemy import insert, select, func, and_
from sqlalchemy.exc import SQLAlchemyError


class BookingDAO(BaseDAO):

    model = Bookings

    @classmethod
    async def add(cls, user_id, room_id: int, date_from: date, date_to: date):
        """
        WITH booked_rooms AS (
            SELECT *
            FROM bookings
            WHERE room_id = 1 AND (
            (date_from >= '2023-05-15' AND date_from <= '2023-06-20')
            OR
            (date_from <= '2023-05-15' AND date_to > '2023-05-15'))
        )
        """
        try:
            async with async_session_maker() as session:
                booked_rooms = (
                    select(Bookings)
                    .where(
                        and_(
                            Bookings.room_id == room_id,
                            Bookings.date_from < date_to,
                            Bookings.date_to > date_from,
                        )
                    )
                    .cte("booked_rooms")
                )
                """
                SELECT rooms.quantity - COUNT(booked_rooms.room_id) FROM rooms
                LEFT JOIN booked_rooms ON booked_rooms.room_id = rooms.id
                WHERE rooms.id = 1
                GROUP BY rooms.quantity, booked_rooms.room_id
                """
                get_room_left = (
                    select(
                        (Rooms.quantity - func.count(booked_rooms.c.room_id)).label(
                            "rooms_left"
                        )
                    )
                    .select_from(Rooms)
                    .join(booked_rooms, booked_rooms.c.room_id == Rooms.id, isouter=True)
                    .where(Rooms.id == room_id)
                    .group_by(Rooms.quantity, booked_rooms.c.room_id)
                )

                # print(get_room_left.compile(engine, compile_kwargs={'literal_binds': True}))

                rooms_left = await session.execute(get_room_left)  # type: ignore
                count_rooms_left: int = rooms_left.scalar()  # type: ignore

                if count_rooms_left > 0:
                    get_price = select(Rooms.price).filter_by(id=room_id)
                    price = await session.execute(get_price)  # type: ignore
                    price: int = price.scalar()  # type: ignore
                    add_booking = (
                        insert(Bookings)
                        .values(
                            room_id=room_id,
                            user_id=user_id,
                            date_from=date_from,
                            date_to=date_to,
                            price=price,
                        )
                        .returning(Bookings)
                    )
                    new_booking = await session.execute(add_booking)
                    await session.commit()
                    return new_booking.scalar()
                else:
                    return None
        except (SQLAlchemyError, Exception) as e:
            if isinstance(e, SQLAlchemyError):
                msg = "Database Exc: "
            elif isinstance(e, Exception):
                msg = "Unknown Exc: "
            extra = {
                "user_id": user_id,
                "room_id": room_id,
                "date_from": date_from,
                "date_to": date_to
            }
            msg += "Cannot add booking" # type: ignore
            logger.error(msg, extra=extra, exc_info=True)


    @classmethod
    async def find_all(cls, user_id: int): # type: ignore
        async with async_session_maker() as session:
            query = (
                select(
                    Bookings.id,
                    Bookings.room_id,
                    Bookings.user_id,
                    Bookings.date_from,
                    Bookings.date_to,
                    Bookings.price,
                    Bookings.total_cost,
                    Bookings.total_days,
                    Rooms.image_id,
                    Rooms.name,
                    Rooms.description,
                    Rooms.services,
                )
                .select_from(Bookings)
                .join(Rooms, Bookings.room_id == Rooms.id)
                .where(Bookings.user_id == user_id)
            )
            result = await session.execute(query)
            return result.mappings().all()

    @classmethod
    async def delete_user_booking(cls, booking_id: int, user_id: int) -> bool:
        return await cls.delete_one(model_id=booking_id, user_id=user_id)
