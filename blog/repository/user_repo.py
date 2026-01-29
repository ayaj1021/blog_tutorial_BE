from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from blog import models, schema
from blog.hashing import Hash


def create(db: Session, request: schema.UserBase):
    hashed_password = Hash.hash_password(request.password)
    request.password = hashed_password
    new_user = models.User(
        name=request.name, email=request.email, password=request.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_by_id(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    return user

def delete(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id)
    if not user.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    user.delete(synchronize_session=False)
    db.commit()
    return {"detail": f"User with id {user_id} deleted successfully"}
