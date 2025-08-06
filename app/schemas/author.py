from pydantic import BaseModel

class AuthorBase(BaseModel):
    fullname: str
    bio: str | None = None
    phone_number: str 
    email: str | None = None

class AuthorCreate(AuthorBase):
    pass

class AuthorRead(AuthorBase):
    id: int

    class Config:
        from_attributes = True
