from pydantic import BaseModel
from datetime import datetime

class CommentBase(BaseModel):
    text: str
    course_id: int

class CommentCreate(CommentBase):
    pass

class CommentRead(CommentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
