

from datetime import date
from app.bookings.dao import BookingDAO


async def test_add_and_get_booking():
    new_booking = await BookingDAO.add(
        user_id=2,
        room_id=2,
        date_from=date.fromisoformat("2023-07-10"),
        date_to=date.fromisoformat("2023-07-24"),
    )
    assert new_booking.user_id == 2 # type: ignore
    assert new_booking.room_id == 2 # type: ignore

    new_booking = await BookingDAO.find_by_id(new_booking.id) # type: ignore
    assert new_booking is not None