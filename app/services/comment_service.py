from sqlalchemy.orm import Session
from app import models, schemas # type: ignore

def create_comment(db: Session, comment: schemas.CommentCreate):
    db_comment = models.Comment(**comment.dict())
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

def get_comment(db: Session, comment_id: int):
    return db.query(models.Comment).filter(models.Comment.id == comment_id).first()

def get_comments_by_course(db: Session, course_id: int):
    return db.query(models.Comment).filter(models.Comment.course_id == course_id).all()

