from fastapi import APIRouter, Query
from typing import Optional
from app.services.items_service import (
    get_all_items,
    get_item_by_id,
    search_items
)
from app.schemas.item import Item, ItemListResponse
from app.services.prediction_service import predict_item_condition
from app.schemas.prediction import (
    ItemPredictionRequest,
    ConditionPredictionResponse,
)

router = APIRouter()


@router.get("/", response_model=ItemListResponse)
def list_items(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    return get_all_items(limit=limit, offset=offset)


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: str):
    return get_item_by_id(item_id)


@router.get("/search/", response_model=ItemListResponse)
def search(
    q: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    condition: Optional[str] = None
):
    return search_items(
        query=q,
        min_price=min_price,
        max_price=max_price,
        condition=condition
    )
    
@router.post(
    "/predict-condition",
    response_model=ConditionPredictionResponse
)
def predict_condition(payload: ItemPredictionRequest):
    return predict_item_condition(payload.model_dump())