from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from blog import models, schema


def get_all(db: Session):
    blogs = db.query(models.Blog).all()
    return blogs


def get_by_id(db: Session, blog_id: int):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id).first()
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {blog_id} not found",
        )
    return blog


def create(db: Session, request: schema.BlogBase):
    new_blog = models.Blog(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def update(db: Session, blog_id: int, request: schema.BlogBase):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id)
    if not blog.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {blog_id} not found",
        )
    blog.update({"title": request.title, "body": request.body})
    db.commit()
    return "updated successfully"


def delete(db: Session, blog_id: int):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id)
    if not blog.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {blog_id} not found",
        )
    blog.delete(synchronize_session=False)
    db.commit()
    return True
