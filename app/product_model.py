from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int
    name: str
    price: float = Field(gt=0)