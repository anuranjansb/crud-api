from fastapi.security import OAuth2PasswordRequestForm
from app.security import verify_password, create_access_token
from app.database import get_db
from sqlalchemy.orm import Session
from app.models import User
from fastapi import APIRouter, Depends, HTTPException

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

credentials_exception = HTTPException(
    status_code=401,
    detail="Invalid email or password",
    headers={"WWW-Authenticate": "Bearer"},
)

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = (
        db.query(User).filter(User.email == form_data.username).first()
    )

    if user is None:
        raise credentials_exception

    if not verify_password(form_data.password, user.hashed_password):
        raise credentials_exception

    access_token = create_access_token(
        data = {"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }