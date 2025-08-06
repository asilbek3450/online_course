from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.video_content import VideoContentCreate, VideoContentRead
from app.services.video_service import get_all, create

router = APIRouter(
    prefix="/videos",
    tags=["Videos"]
)

@router.get("/", response_model=list[VideoContentRead])
def get_videos(db: Session = Depends(get_db)):
    return get_all(db)

@router.post("/", response_model=VideoContentRead)
def create_video(video: VideoContentCreate, db: Session = Depends(get_db)):
    return create(db, video)
