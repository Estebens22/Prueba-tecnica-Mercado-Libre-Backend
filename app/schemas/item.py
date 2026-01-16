from typing import List, Optional
from pydantic import BaseModel


class Shipping(BaseModel):
    free_shipping: Optional[bool] = False
    mode: Optional[str] = None


class Item(BaseModel):
    id: str
    title: str
    price: float
    condition: str
    category_id: Optional[str]
    initial_quantity: Optional[int]
    available_quantity: Optional[int]
    accepts_mercadopago: Optional[bool]
    shipping: Optional[Shipping]


class ItemListResponse(BaseModel):
    total: int
    items: List[Item]