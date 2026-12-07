from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Clothing(Base):
    __tablename__ = "clothing"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String, index=True)  # e.g., "Shirt", "Pants", "Shoes"
    description = Column(Text, nullable=True)  # Detailed description of the item
    original_price = Column(Float)
    sale_price = Column(Float, nullable=True)  # Sale price, if on sale
    image_url = Column(String, nullable=True)  # URL to product image
    category_id = Column(Integer, ForeignKey("categories.id"))

    category = relationship("Category")