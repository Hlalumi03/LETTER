from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.category import CategoryCreate, Category
from app.services.category_service import CategoryService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/categories/", response_model=Category)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.create_category(category)

@router.get("/categories/", response_model=list[Category])
def read_categories(db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.get_categories()

@router.get("/categories/{category_id}", response_model=Category)
def read_category(category_id: int, db: Session = Depends(get_db)):
    service = CategoryService(db)
    db_category = service.get_category(category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category