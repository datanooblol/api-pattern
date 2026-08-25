from fastapi import APIRouter, Depends, HTTPException

from dependencies import get_item_service
from schemas.item import ItemCreate, ItemRead, ItemUpdate
from services.item_service import ItemService

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=list[ItemRead])
async def list_items(service: ItemService = Depends(get_item_service)):
    items = await service.list_items()
    return [ItemRead.from_domain(item) for item in items]


@router.get("/{item_id}", response_model=ItemRead)
async def get_item(item_id: str, service: ItemService = Depends(get_item_service)):
    item = await service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="item not found")
    return ItemRead.from_domain(item)


@router.post("", response_model=ItemRead, status_code=201)
async def create_item(payload: ItemCreate, service: ItemService = Depends(get_item_service)):
    try:
        item = await service.create_item(payload.name, payload.description, payload.price)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return ItemRead.from_domain(item)


@router.put("/{item_id}", response_model=ItemRead)
async def update_item(
    item_id: str, payload: ItemUpdate, service: ItemService = Depends(get_item_service)
):
    try:
        item = await service.update_item(
            item_id, payload.name, payload.description, payload.price
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    if item is None:
        raise HTTPException(status_code=404, detail="item not found")
    return ItemRead.from_domain(item)


@router.delete("/{item_id}", status_code=204)
async def delete_item(item_id: str, service: ItemService = Depends(get_item_service)):
    deleted = await service.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="item not found")
