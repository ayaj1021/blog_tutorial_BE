# @app.post("/blog", status_code=status.HTTP_201_CREATED, tags=["Blogs"])
# async def create_blog(request: schema.BlogBase, db: Session = Depends(get_db)):
#     new_blog = models.Blog(title=request.title, body=request.body, user_id=1)
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)

#     return new_blog


# @app.get("/blog", status_code=200, response_model=list[schema.BlogResponse], tags=["Blogs"])
# async def get_blogs(db: Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs


# @app.get(
#     "/blog/{id}", status_code=status.HTTP_200_OK, response_model=schema.BlogResponse, tags=["Blogs"]
# )
# async def get_single_blog(blog_id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == blog_id).first()
#     if not blog:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {blog_id} not found",
#         )
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {"detail": f"Blog with id {blog_id} not found"}
#     return blog


# @app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Blogs"])
# async def delete_blog(blog_id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == blog_id)
#     if not blog.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {blog_id} not found",
#         )
#     blog.delete(synchronize_session=False)
#     db.commit()
#     return {"detail": f"Blog with id {blog_id} deleted successfully"}


# @app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED, tags=["Blogs"])
# async def update_blog(
#     blog_id: int, request: schema.BlogBase, db: Session = Depends(get_db)
# ):
#     blog = db.query(models.Blog).filter(models.Blog.id == blog_id)
#     if not blog.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {blog_id} not found",
#         )
#     blog.update({"title": request.title, "body": request.body})
#     db.commit()
#     return "updated successfully"


# @app.post(
#     "/user",
#     status_code=status.HTTP_201_CREATED,
#     response_model=schema.UserResponse,
#     tags=["Users"]
# )
# async def create_user(
#     request: schema.UserBase,
#     db: Session = Depends(get_db),
# ):
#     # hashed_password = pwd_cxt.hash(request.password)

#     hashed_password = Hash.hash_password(request.password)
#     request.password = hashed_password
#     new_user = models.User(
#         name=request.name, email=request.email, password=request.password
#     )
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user


# @app.get(
#     "/user{id}",
#     status_code=status.HTTP_200_OK,
#     response_model=schema.UserResponse,
#     tags=["Users"]
# )
# async def get_users(user_id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == user_id).first()
#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="No users found",
#         )

#     return user


# @app.delete("/user/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Users"])
# async def delete_user(user_id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == user_id)
#     if not user.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"User with id {user_id} not found",
#         )
#     user.delete(synchronize_session=False)
#     db.commit()
#     return {"detail": f"User with id {user_id} deleted successfully"}
