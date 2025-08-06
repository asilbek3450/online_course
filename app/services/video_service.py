from sqlalchemy.orm import Session
from app import models, schemas # type: ignore

def create_video(db: Session, video: schemas.VideoCreate):
    db_video = models.VideoContent(**video.dict())
    db.add(db_video)
    db.commit()
    db.refresh(db_video)
    return db_video

def get_video(db: Session, video_id: int):
    return db.query(models.VideoContent).filter(models.VideoContent.id == video_id).first()

def get_all_videos(db: Session):
    return db.query(models.VideoContent).all()
