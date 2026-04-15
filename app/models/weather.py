from sqlalchemy import Column, ForeignKey, Integer, String, Float, DateTime
from uuid import uuid4
from datetime import datetime

from sqlalchemy.orm import relationship
from app.db.base import Base

class WeatherHistory(Base):
    __tablename__ = "weather_history"

    id = Column(String, default=lambda: str(uuid4()), primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    city = Column(String, index=True)
    temperature = Column(Float)
    weather_type = Column(String)
    humidity = Column(Integer)
    searched_at = Column(DateTime, default=datetime.utcnow)
    feels_like = Column(Float)
    pressure = Column(Integer)
    wind_speed = Column(Float)
    clouds = Column(Integer)
    description = Column(String)
    
    user = relationship("User", back_populates="weather_history")