from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.author import AuthorCreate, AuthorRead
from app.services.author_service import get_all_authors, create_author # type: ignore

router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)

@router.get("/", response_model=list[AuthorRead])
def get_authors(db: Session = Depends(get_db)):
    return get_all_authors(db)

@router.post("/", response_model=AuthorRead)
def create_author(author: AuthorCreate, db: Session = Depends(get_db)):
    return create_author(db, author) # type: ignore
