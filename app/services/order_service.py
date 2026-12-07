from sqlalchemy.orm import Session
from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate
from app.models.clothing import Clothing
from app.models.cart import Cart
from fastapi import HTTPException

class OrderService:
    def __init__(self, db: Session):
        self.db = db

    def create_order(self, user_id: int, order: OrderCreate) -> Order:
        try:
            total_price = 0
            order_items = []
            for item in order.items:
                clothing = self.db.query(Clothing).filter(Clothing.id == item.clothing_id).first()
                if not clothing:
                    raise ValueError(f"Clothing item {item.clothing_id} not found")
                price = clothing.sale_price if clothing.sale_price else clothing.original_price
                total_price += price * item.quantity
                order_items.append(OrderItem(clothing_id=item.clothing_id, quantity=item.quantity, price=price))

            db_order = Order(user_id=user_id, total_price=total_price, items=order_items)
            self.db.add(db_order)
            self.db.commit()
            self.db.refresh(db_order)
            return db_order
        except ValueError as e:
            self.db.rollback()
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to create order: {str(e)}")

    def get_orders(self, user_id: int):
        try:
            return self.db.query(Order).filter(Order.user_id == user_id).all()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to retrieve orders: {str(e)}")

    def get_order(self, order_id: int, user_id: int):
        try:
            return self.db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to retrieve order: {str(e)}")