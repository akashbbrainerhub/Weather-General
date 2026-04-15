from pydantic import BaseModel
from datetime import datetime

class WeatherResponse(BaseModel):
    city: str
    temperature: float
    weather_type: str
    humidity: int

class WeatherHistoryResponse(WeatherResponse):
    id: int
    searched_at: datetime

    class Config:
        orm_mode = True