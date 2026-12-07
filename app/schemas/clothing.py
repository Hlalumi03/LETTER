from pydantic import BaseModel, ConfigDict
from typing import Optional

class ClothingBase(BaseModel):
    name: str
    type: str
    description: Optional[str] = None
    original_price: float
    sale_price: Optional[float] = None
    image_url: Optional[str] = None
    category_id: int

class ClothingCreate(ClothingBase):
    pass

class Clothing(ClothingBase):
    id: int

    model_config = ConfigDict(from_attributes=True)