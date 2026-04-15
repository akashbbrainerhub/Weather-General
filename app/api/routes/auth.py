from fastapi import APIRouter, Depends, HTTPException ,File, UploadFile ,Form ,BackgroundTasks
from sqlalchemy.orm import Session
from uuid import uuid4
import os
import shutil
from app.core.security import create_access_token, verify_password
from app.db.base import Base
from app.models.user import User
from app.schemas import user
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.db.session import get_db
from app.core.security import hash_password
router = APIRouter()

def welcome_email(name: str, email: str):
    with open("welcome_email.txt", "a") as f:
        f.write(f"Welcome {name}! Your email {email} has been registered successfully.\n")

@router.post("/register", response_model=UserResponse)
def register(
    background_tasks: BackgroundTasks,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    user_validate = UserCreate(name=name, email=email, password=password)
    print(user_validate)
    db_user = db.query(User).filter(User.email == email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    file_path = None
    if file:
        filename = f"{uuid4()}_{file.filename}"
        file_path = f"uploads/{filename}"

        os.makedirs("uploads", exist_ok=True)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    background_tasks.add_task(welcome_email, name, email)
    new_user = User(
        email=email,
        profile_picture=file_path if file else None,
        name=name,
        password=hash_password(password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": db_user.email})
    response = UserResponse.from_orm(db_user)

    return {"user": response, "access_token": token, "token_type": "bearer"}

@router.get("/logout")
def logout():
    return {"message": "Logged out successfully"}