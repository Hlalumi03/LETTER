from pydantic import BaseModel, ConfigDict

class CartBase(BaseModel):
    clothing_id: int
    quantity: int = 1

class CartCreate(CartBase):
    pass

class Cart(CartBase):
    id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)