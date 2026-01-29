from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from blog import schema
from blog.database import get_db
from blog.repository import user_repo

router = APIRouter(prefix="/user", tags=["Users"])


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=schema.UserResponse
)
async def create_user(request: schema.UserBase, db: Session = Depends(get_db)):
    return user_repo.create(db, request=request)


@router.get(
    "/{user_id}", status_code=status.HTTP_200_OK, response_model=schema.UserResponse
)
async def get_users(user_id: int, db: Session = Depends(get_db)):
    return user_repo.get_by_id(db, user_id=user_id)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    return user_repo.delete(db, user_id=user_id)
