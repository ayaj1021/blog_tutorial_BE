from pydantic import BaseModel



class BlogBase(BaseModel):
    title: str
    body: str


class UserResponse(BaseModel):
    # status: bool
    # message: str
    # id: int
    name: str
    email: str
    blogs: list[BlogBase] = []

    class Config:
        orm_mode = True

class BlogResponse(BaseModel):
    id: int
    title: str
    body: str
    owner: UserResponse
    class Config:
        orm_mode = True


class UserBase(BaseModel):
    name: str
    email: str
    password: str


class Login(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None