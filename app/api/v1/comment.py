from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.comment import CommentCreate, CommentRead
from app.services.comment_service import get_all, create

router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)

@router.get("/", response_model=list[CommentRead])
def get_comments(db: Session = Depends(get_db)):
    return get_all(db)

@router.post("/", response_model=CommentRead)
def create_comment(comment: CommentCreate, db: Session = Depends(get_db)):
    return create(db, comment)
