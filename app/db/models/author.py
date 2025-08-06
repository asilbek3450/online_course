from sqlalchemy import Column, Integer, String, Text
from base import Base

class Author(Base):
    __tablename__ = "authors"
    id = Column(Integer, primary_key=True)
    fullname = Column(String, nullable=False)
    bio = Column(Text)
    phone_number = Column(String, nullable=False)
    email = Column(String)
    