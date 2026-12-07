from pydantic import BaseModel, ConfigDict
from typing import List

class OrderItemBase(BaseModel):
    clothing_id: int
    quantity: int

class OrderCreate(BaseModel):
    items: List[OrderItemBase]

class Order(OrderCreate):
    id: int
    user_id: int
    total_price: float
    status: str

    model_config = ConfigDict(from_attributes=True)