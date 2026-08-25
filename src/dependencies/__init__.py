from fastapi import Depends, Request

from repositories.base import ItemRepository
from services.item_service import ItemService


def get_item_repository(request: Request) -> ItemRepository:
    return request.app.state.item_repository


def get_item_service(repository: ItemRepository = Depends(get_item_repository)) -> ItemService:
    return ItemService(repository)
