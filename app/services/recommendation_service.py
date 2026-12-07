from sqlalchemy.orm import Session
from app.models.clothing import Clothing
from app.models.user_choice import UserChoice

class RecommendationService:
    def __init__(self, db: Session):
        self.db = db

    def get_recommendations(self, user_id: int):
        # Simple recommendation: items from categories user has viewed/purchased
        user_choices = self.db.query(UserChoice).filter(UserChoice.user_id == user_id).all()
        category_ids = set()
        for choice in user_choices:
            clothing = self.db.query(Clothing).filter(Clothing.id == choice.clothing_id).first()
            if clothing:
                category_ids.add(clothing.category_id)

        if not category_ids:
            # Default: popular items
            return self.db.query(Clothing).limit(5).all()

        recommendations = self.db.query(Clothing).filter(Clothing.category_id.in_(category_ids)).limit(5).all()
        return recommendations