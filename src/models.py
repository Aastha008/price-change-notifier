from pydantic import BaseModel, Field, HttpUrl
from datetime import datetime
from typing import Optional

class Product(BaseModel):
    id: Optional[int] = None
    url: HttpUrl
    name: str
    target_price: float
    last_price: Optional[float] = None

class PriceHistory(BaseModel):
    product_id: int
    price: float
    timestamp: datetime = Field(default_factory=datetime.now)