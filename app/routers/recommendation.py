from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services.recommendation_service import RecommendationService
from app.auth import get_current_user
from app.models.user import User
from app.schemas.clothing import Clothing

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/recommendations/", response_model=list[Clothing])
def get_recommendations(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = RecommendationService(db)
    return service.get_recommendations(current_user.id)