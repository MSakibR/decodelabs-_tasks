from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, crud
from database import engine, get_db

# Create Tables automatically on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project 2: Database Integration (CRUD)")


# 1. CREATE USER (POST) -> 201 Created
@app.post(
    "/api/users",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)


# 2. READ ALL USERS (GET) -> 200 OK
@app.get(
    "/api/users",
    response_model=List[schemas.UserResponse],
    status_code=status.HTTP_200_OK,
)
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_users(db, skip=skip, limit=limit)


# 3. READ SINGLE USER BY ID (GET) -> 200 OK
@app.get(
    "/api/users/{user_id}",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_200_OK,
)
def read_user(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user_by_id(db, user_id=user_id)


# 4. UPDATE USER (PUT/PATCH) -> 200 OK
@app.patch(
    "/api/users/{user_id}",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_200_OK,
)
def update_user(
    user_id: int, user_update: schemas.UserUpdate, db: Session = Depends(get_db)
):
    return crud.update_user(db=db, user_id=user_id, user_update=user_update)


# 5. DELETE USER (DELETE) -> 204 No Content
@app.delete("/api/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return crud.delete_user(db=db, user_id=user_id)
