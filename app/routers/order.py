from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.order import OrderCreate, Order
from app.services.order_service import OrderService
from app.auth import get_current_user
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/orders/", response_model=Order)
def create_order(order: OrderCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = OrderService(db)
    try:
        return service.create_order(current_user.id, order)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/orders/", response_model=list[Order])
def get_orders(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = OrderService(db)
    return service.get_orders(current_user.id)

@router.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = OrderService(db)
    order = service.get_order(order_id, current_user.id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order