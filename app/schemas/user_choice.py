from pydantic import BaseModel, ConfigDict

class UserChoiceBase(BaseModel):
    clothing_id: int
    action: str

class UserChoiceCreate(UserChoiceBase):
    pass

class UserChoice(UserChoiceBase):
    id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)