from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.cart import CartCreate, Cart
from app.schemas.user_choice import UserChoiceCreate, UserChoice
from app.services.cart_service import CartService, UserChoiceService
from app.auth import get_current_user
from app.models.user import User
from app.websocket import manager

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/cart/", response_model=Cart)
async def add_to_cart(cart_item: CartCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = CartService(db)
    cart_item_db = service.add_to_cart(current_user.id, cart_item)
    await manager.broadcast(f"User {current_user.username} added item to cart")
    return cart_item_db

@router.get("/cart/", response_model=list[Cart])
def get_cart(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = CartService(db)
    return service.get_cart(current_user.id)

@router.delete("/cart/{cart_id}")
def remove_from_cart(cart_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = CartService(db)
    item = service.remove_from_cart(current_user.id, cart_id)
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    return {"message": "Item removed"}

@router.post("/choices/", response_model=UserChoice)
def record_choice(choice: UserChoiceCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = UserChoiceService(db)
    return service.record_choice(current_user.id, choice)