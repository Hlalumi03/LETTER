from sqlalchemy.orm import Session
from app.models.review import Review
from app.schemas.review import ReviewCreate

class ReviewService:
    def __init__(self, db: Session):
        self.db = db

    def create_review(self, review: ReviewCreate, user_id: int) -> Review:
        db_review = Review(**review.dict(), user_id=user_id)
        self.db.add(db_review)
        self.db.commit()
        self.db.refresh(db_review)
        return db_review

    def get_reviews_for_clothing(self, clothing_id: int):
        return self.db.query(Review).filter(Review.clothing_id == clothing_id).all()

    def get_user_reviews(self, user_id: int):
        return self.db.query(Review).filter(Review.user_id == user_id).all()