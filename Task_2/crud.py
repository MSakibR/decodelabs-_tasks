from sqlalchemy.orm import Session
import models, schemas
from fastapi import HTTPException, status


# READ ALL
def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()


# READ ONE BY ID
def get_user_by_id(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found",
        )
    return user


# CREATE
def create_user(db: Session, user: schemas.UserCreate):
    # Prevent Duplicate Email Entries
    existing_user = (
        db.query(models.User).filter(models.User.email == user.email).first()
    )
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is already registered!",
        )

    db_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password,  # Real project-এ passowrd hash করা উচিত
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# UPDATE (PUT/PATCH)
def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = get_user_by_id(db, user_id)

    # Check if updated email collides with another user
    if user_update.email and user_update.email != db_user.email:
        email_check = (
            db.query(models.User).filter(models.User.email == user_update.email).first()
        )
        if email_check:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email is already in use by another user!",
            )

    update_data = user_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)
    return db_user


# DELETE
def delete_user(db: Session, user_id: int):
    db_user = get_user_by_id(db, user_id)
    db.delete(db_user)
    db.commit()
    return None
