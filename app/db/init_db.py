from app.db.database import Base, engine
from app.db.models.category import Category
from app.db.models.author import Author
from app.db.models.course import Course
from app.db.models.video import VideoContent
from app.db.models.comment import Comment

def init_db():
    Base.metadata.create_all(bind=engine)
