from sqlalchemy import Column, Date, Integer, ForeignKey, CheckConstraint, Computed, String, JSON
from app.database import Base


class Rooms(Base):
    __tablename__ = 'rooms'
    __table_args__ = (
        CheckConstraint('price > 0', name= 'check_room_price_positive'),
    )

    id = Column(Integer, primary_key=True, nullable=False)
    hotel_id = Column(Integer, ForeignKey('hotels.id'), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Integer, nullable=False)
    services = Column(JSON)
    quantity = Column(Integer, nullable=False)
    image_id = Column(Integer)



