from sqlalchemy.orm import Session
from app.models.clothing import Clothing
from app.schemas.clothing import ClothingCreate

class ClothingService:
    def __init__(self, db: Session):
        self.db = db

    def create_clothing(self, clothing: ClothingCreate) -> Clothing:
        db_clothing = Clothing(**clothing.dict())
        self.db.add(db_clothing)
        self.db.commit()
        self.db.refresh(db_clothing)
        return db_clothing

    def get_clothing_items(self, skip: int = 0, limit: int = 100):
        return self.db.query(Clothing).offset(skip).limit(limit).all()

    def get_clothing_by_category(self, category_id: int):
        return self.db.query(Clothing).filter(Clothing.category_id == category_id).all()

    def search_clothing(self, query: str):
        from sqlalchemy import or_, and_
        return self.db.query(Clothing).filter(
            or_(
                Clothing.name.ilike(f"%{query}%"), 
                Clothing.type.ilike(f"%{query}%"),
                and_(Clothing.description.isnot(None), Clothing.description.ilike(f"%{query}%"))
            )
        ).all()

    def filter_clothing(self, category_id: int = None, min_price: float = None, max_price: float = None):
        query = self.db.query(Clothing)
        if category_id:
            query = query.filter(Clothing.category_id == category_id)
        if min_price is not None:
            query = query.filter(Clothing.original_price >= min_price)
        if max_price is not None:
            query = query.filter(Clothing.original_price <= max_price)
        return query.all()