from sqlalchemy import Column, Integer, String, ForeignKey
from base import Base

class VideoContent(Base):
    __tablename__ = "videos"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    url = Column(String, nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"))
