from sqlalchemy import Column, Integer, String, column
from uuid import uuid4

from sqlalchemy.orm import relationship
from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    id = Column(String, default=lambda: str(uuid4()), primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    profile_picture = Column(String)
    password = Column(String)
    
    weather_history = relationship("WeatherHistory", back_populates="user")