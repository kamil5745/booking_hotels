from sqlalchemy import Column, Integer, ForeignKey, CheckConstraint, String, JSON
from sqlalchemy.orm import relationship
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
    quantity = Column(Integer)
    image_id = Column(Integer)

    hotel = relationship("Hotels", back_populates='room')
    booking = relationship('Bookings', back_populates='room')

    
    def __str__(self) -> str:
        return f'Номер {self.name}'