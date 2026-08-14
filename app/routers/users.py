from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserResponse,UserCreate
from app.security import hash_password

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model = list[UserResponse])
def get_users(
    db: Session=Depends(get_db)
):
    users = db.query(User).all()
    return users

@router.get("/{id}", response_model = UserResponse)
def get_user(
    id: int,
    db: Session=Depends(get_db)
):
    user = db.query(User).filter(User.id==id).first()
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return user


@router.post("/", response_model = UserResponse, status_code=201)
def create_user(
    user:UserCreate,
    db: Session=Depends(get_db)
):
    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.put("/{id}", response_model = UserResponse)
def update_user(
    id: int,
    user_data: UserCreate,
    db: Session=Depends(get_db)
):

    db_user = db.query(User).filter(User.id==id).first()

    if db_user is None:
        raise HTTPException(
            status_code = 404,
            detail="User Not Found"
        )
    db_user.name = user_data.name
    db_user.email = user_data.email

    db.commit()
    db.refresh(db_user)


    

    return db_user


@router.delete("/{id}")
def delete_user(
    id: int,
    db: Session=Depends(get_db)

):
    db_user = db.query(User).filter(User.id == id).first()
    if db_user is None:
        raise HTTPException(
            status_code = 404,
            detail="User Not Found"
        )
    
    db.delete(db_user)
    db.commit()

    return {"message": "User deleted Succesfully"}


