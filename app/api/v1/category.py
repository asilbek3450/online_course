from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.category import CategoryCreate, CategoryRead
from app.services.category_service import create_category, get_all_categories, get_category

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

@router.get("/", response_model=list[CategoryRead])
def get_categories(db: Session = Depends(get_db)):
    return get_all_categories(db)

@router.post("/", response_model=CategoryRead)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return create_category(db, category)
