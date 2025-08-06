from pydantic import BaseModel

class VideoBase(BaseModel):
    title: str
    url: str
    course_id: int

class VideoCreate(VideoBase):
    pass

class VideoRead(VideoBase):
    id: int

    class Config:
        from_attributes = True
