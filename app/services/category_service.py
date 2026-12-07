from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate

class CategoryService:
    def __init__(self, db: Session):
        self.db = db

    def create_category(self, category: CategoryCreate) -> Category:
        db_category = Category(**category.dict())
        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category

    def get_categories(self):
        return self.db.query(Category).all()

    def get_category(self, category_id: int):
        return self.db.query(Category).filter(Category.id == category_id).first()

    def get_category_by_name(self, name: str):
        return self.db.query(Category).filter(Category.name == name).first()