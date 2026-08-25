from domain.item import Item
from repositories.base import ItemRepository


class ItemService:
    """Business logic. Depends only on the ItemRepository contract, never on a concrete backend."""

    def __init__(self, repository: ItemRepository):
        self._repository = repository

    async def get_item(self, item_id: str) -> Item | None:
        return await self._repository.get(item_id)

    async def list_items(self) -> list[Item]:
        return await self._repository.list()

    async def create_item(self, name: str, description: str | None, price: float) -> Item:
        if price < 0:
            raise ValueError("price cannot be negative")
        item = Item(name=name, description=description, price=price)
        return await self._repository.add(item)

    async def update_item(
        self, item_id: str, name: str, description: str | None, price: float
    ) -> Item | None:
        if price < 0:
            raise ValueError("price cannot be negative")
        item = Item(id=item_id, name=name, description=description, price=price)
        return await self._repository.update(item)

    async def delete_item(self, item_id: str) -> bool:
        return await self._repository.delete(item_id)
