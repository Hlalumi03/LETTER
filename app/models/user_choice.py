from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

class UserChoice(Base):
    __tablename__ = "user_choices"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    clothing_id = Column(Integer, ForeignKey("clothing.id"))
    action = Column(String)  # viewed, favorited, purchased
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User")
    clothing = relationship("Clothing")