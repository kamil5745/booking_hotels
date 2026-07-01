from fastapi import FastAPI, Query, Depends
from datetime import date
from typing import Annotated

from app.bookings.router import router as router_bookings
from app.users.router import router as router_users
from app.hotels.router import router as router_hotels
from app.hotels.rooms.router import router as router_rooms


app = FastAPI()

app.include_router(router_users)
app.include_router(router_bookings)
app.include_router(router_hotels)
app.include_router(router_rooms)


class SHotelsSearchArgs:
    def __init__(
        self,
        location: str,
        date_from: date, 
        date_to: date,
        stars: Annotated[int | None, Query(ge=1, le=5)] = None,
        has_spa: bool | None = None
    ):
        self.location = location
        self.date_from = date_from
        self.date_to = date_to
        self.stars = stars
        self.has_spa = has_spa

'''
@router.get('/{location}', response_model = list[SHotel])
def get_hotels(
    search_args: SHotelsSearchArgs = Depends()
):
    return search_args
'''