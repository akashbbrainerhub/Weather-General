from fastapi import FastAPI
from app.api.routes.auth import router as auth_router
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.weather import router as weather_router

app = FastAPI()
app.include_router(auth_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(weather_router)