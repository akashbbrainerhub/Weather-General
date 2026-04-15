from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from datetime import datetime
from app.core.weather import fetch_forecast, fetch_weather, save_weather
from app.models.weather import WeatherHistory
from app.models.user import User
from app.core.security import get_current_user

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("/", response_model=dict)
def get_weather(
    city: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = fetch_weather(city)
    save_weather(db, data, current_user.id)
    return data

@router.get("/history")
def get_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(WeatherHistory).filter(WeatherHistory.user_id == current_user.id).all()



@router.get("/history/filter")
def filter_history(
    city: str = None,
    weather_type: str = None,
    start_date: datetime = None,
    end_date: datetime = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(WeatherHistory).filter(WeatherHistory.user_id == current_user.id)

    if city:
        query = query.filter(WeatherHistory.city == city)

    if weather_type:
        query = query.filter(WeatherHistory.weather_type == weather_type)

    if start_date and end_date:
        query = query.filter(
            WeatherHistory.searched_at.between(start_date, end_date)
        )

    return query.all()

@router.get("/forecast")
def forecast(city: str, current_user: User = Depends(get_current_user)):
    return fetch_forecast(city)

@router.get("/clear")
def clear_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db.query(WeatherHistory).filter(WeatherHistory.user_id == current_user.id).delete()
    db.commit()
    return {"message": "Weather history cleared"}