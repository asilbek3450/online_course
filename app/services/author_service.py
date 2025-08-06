from sqlalchemy.orm import Session
from app import models, schemas # type: ignore

def create_author(db: Session, author: schemas.AuthorCreate):
    db_author = models.Author(**author.dict())
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author

def get_author(db: Session, author_id: int):
    return db.query(models.Author).filter(models.Author.id == author_id).first()

def get_all_authors(db: Session):
    return db.query(models.Author).all()
