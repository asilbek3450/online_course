from pydantic import BaseModel

class CourseBase(BaseModel):
    title: str
    description: str | None = None
    category_id: int
    author_id: int

class CourseCreate(CourseBase):
    pass

class CourseRead(CourseBase):
    id: int

    class Config:
        from_attributes = True
