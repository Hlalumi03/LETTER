from app.database import SessionLocal
from app.services.category_service import CategoryService
from app.schemas.category import CategoryCreate

def seed_categories():
    db = SessionLocal()
    service = CategoryService(db)

    categories = [
        {"name": "Men's Wear", "image_url": "https://picsum.photos/200/200?random=men"},
        {"name": "Women's Wear", "image_url": "https://picsum.photos/200/200?random=women"},
        {"name": "Accessories", "image_url": "https://picsum.photos/200/200?random=acc"},
        {"name": "Shoes", "image_url": "https://picsum.photos/200/200?random=shoes"},
    ]

    for cat in categories:
        service.create_category(CategoryCreate(**cat))
        print(f"Created category: {cat['name']}")

    db.close()

if __name__ == "__main__":
    seed_categories()