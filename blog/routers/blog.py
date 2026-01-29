from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from blog import schema, oauth2
from blog.database import get_db
from blog.repository import blog_repo


router = APIRouter(prefix="/blog", tags=["Blogs"])


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=schema.BlogResponse
)
async def create_blog(
    request: schema.BlogBase,
    db: Session = Depends(get_db),
    current_user: schema.UserBase = Depends(oauth2.get_current_user),
):
    return blog_repo.create(db, request=request)


@router.get("/", status_code=200, response_model=list[schema.BlogResponse])
async def get_all_blogs(
    db: Session = Depends(get_db),
    current_user: schema.UserBase = Depends(oauth2.get_current_user),
):
    return blog_repo.get_all(db)


@router.get(
    "/{blog_id}", status_code=status.HTTP_200_OK, response_model=schema.BlogResponse
)
async def get_single_blog(
    blog_id: int,
    db: Session = Depends(get_db),
    current_user: schema.UserBase = Depends(oauth2.get_current_user),
):
    return blog_repo.get_by_id(db, blog_id=blog_id)


@router.delete("/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_blog(
    blog_id: int,
    db: Session = Depends(get_db),
    current_user: schema.UserBase = Depends(oauth2.get_current_user),
):
    return blog_repo.delete(db, blog_id=blog_id)


@router.put("/{blog_id}", status_code=status.HTTP_202_ACCEPTED)
async def update_blog(
    blog_id: int,
    request: schema.BlogBase,
    db: Session = Depends(get_db),
    current_user: schema.UserBase = Depends(oauth2.get_current_user),
):
    return blog_repo.update(db, blog_id=blog_id, request=request)
