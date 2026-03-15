from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.schemas.user_schema import UserSignup, UserLogin
from app.services.auth_service import (
    signup_user,
    login_user,
    get_all_users,
    get_current_user
)

from app.database.database import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup")
def signup(user: UserSignup, db: Session = Depends(get_db)):
    return signup_user(user, db)


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return login_user(form_data.username, form_data.password, db)


@router.get("/allusers")
def all_users(db: Session = Depends(get_db)):
    return get_all_users(db)


@router.get("/me")
def get_me(current_user = Depends(get_current_user)):
    return current_user

@router.post("/forgotpassword")
def forgot_password(email: str):
    return {"message": "Password reset link sent to email(not made now)"}