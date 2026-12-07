from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.clothing import ClothingCreate, Clothing
from app.services.clothing_service import ClothingService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/clothing/", response_model=Clothing)
def create_clothing(clothing: ClothingCreate, db: Session = Depends(get_db)):
    service = ClothingService(db)
    return service.create_clothing(clothing)

@router.get("/clothing/", response_model=list[Clothing])
def read_clothing_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = ClothingService(db)
    return service.get_clothing_items(skip=skip, limit=limit)

@router.get("/clothing/category/{category_id}", response_model=list[Clothing])
def read_clothing_by_category(category_id: int, db: Session = Depends(get_db)):
    service = ClothingService(db)
    return service.get_clothing_by_category(category_id)

@router.get("/clothing/{clothing_id}", response_model=Clothing)
def read_clothing(clothing_id: int, db: Session = Depends(get_db)):
    service = ClothingService(db)
    db_clothing = service.get_clothing(clothing_id)
    if db_clothing is None:
        raise HTTPException(status_code=404, detail="Clothing item not found")
    return db_clothing

@router.get("/clothing/search/", response_model=list[Clothing])
def search_clothing(query: str, db: Session = Depends(get_db)):
    service = ClothingService(db)
    return service.search_clothing(query)

@router.get("/clothing/filter/", response_model=list[Clothing])
def filter_clothing(
    category_id: int = None,
    min_price: float = None,
    max_price: float = None,
    db: Session = Depends(get_db)
):
    service = ClothingService(db)
    return service.filter_clothing(category_id, min_price, max_price)