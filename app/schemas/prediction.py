from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any


class ConditionPredictionRequest(BaseModel):
    id: str
    title: str
    price: Optional[float] = None
    initial_quantity: Optional[int] = None
    available_quantity: Optional[int] = None
    category_id: Optional[str] = None
    accepts_mercadopago: Optional[bool] = None
    shipping: Optional[Dict[str, Any]] = None
    pictures: Optional[list] = None


class ConditionPredictionResponse(BaseModel):
    predicted_condition: str
    confidence: float

class ItemPredictionRequest(BaseModel):
    id: str
    title: str

    price: Optional[float] = None
    initial_quantity: Optional[int] = None
    available_quantity: Optional[int] = None

    category_id: Optional[str] = None
    accepts_mercadopago: Optional[bool] = None
    shipping: Optional[Dict[str, Any]] = None
    pictures: Optional[List[Any]] = None