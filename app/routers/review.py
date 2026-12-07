from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.review import ReviewCreate, Review
from app.services.review_service import ReviewService
from app.auth import get_current_user
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/reviews/", response_model=Review)
def create_review(review: ReviewCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = ReviewService(db)
    return service.create_review(review, current_user.id)

@router.get("/reviews/clothing/{clothing_id}", response_model=list[Review])
def read_reviews_for_clothing(clothing_id: int, db: Session = Depends(get_db)):
    service = ReviewService(db)
    return service.get_reviews_for_clothing(clothing_id)

@router.get("/reviews/user/", response_model=list[Review])
def read_user_reviews(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = ReviewService(db)
    return service.get_user_reviews(current_user.id)