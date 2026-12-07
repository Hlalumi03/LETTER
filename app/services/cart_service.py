from sqlalchemy.orm import Session
from app.models.cart import Cart
from app.schemas.cart import CartCreate
from app.models.user_choice import UserChoice
from app.schemas.user_choice import UserChoiceCreate
from fastapi import HTTPException

class CartService:
    def __init__(self, db: Session):
        self.db = db

    def add_to_cart(self, user_id: int, cart_item: CartCreate) -> Cart:
        try:
            # Check if item already in cart
            existing = self.db.query(Cart).filter(Cart.user_id == user_id, Cart.clothing_id == cart_item.clothing_id).first()
            if existing:
                existing.quantity += cart_item.quantity
                self.db.commit()
                self.db.refresh(existing)
                return existing
            db_cart = Cart(user_id=user_id, **cart_item.dict())
            self.db.add(db_cart)
            self.db.commit()
            self.db.refresh(db_cart)
            return db_cart
        except Exception as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to add item to cart: {str(e)}")

    def get_cart(self, user_id: int):
        try:
            return self.db.query(Cart).filter(Cart.user_id == user_id).all()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to retrieve cart: {str(e)}")

    def remove_from_cart(self, user_id: int, cart_id: int):
        try:
            cart_item = self.db.query(Cart).filter(Cart.id == cart_id, Cart.user_id == user_id).first()
            if cart_item:
                self.db.delete(cart_item)
                self.db.commit()
            return cart_item
        except Exception as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to remove item from cart: {str(e)}")

class UserChoiceService:
    def __init__(self, db: Session):
        self.db = db

    def record_choice(self, user_id: int, choice: UserChoiceCreate) -> UserChoice:
        db_choice = UserChoice(user_id=user_id, **choice.dict())
        self.db.add(db_choice)
        self.db.commit()
        self.db.refresh(db_choice)
        return db_choice

    def get_user_choices(self, user_id: int):
        return self.db.query(UserChoice).filter(UserChoice.user_id == user_id).all()