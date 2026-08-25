from __future__ import annotations

from abc import ABC, abstractmethod

from domain.item import Item


class ItemRepository(ABC):
    """Contract every storage backend (sqlite, postgres, dynamodb, ...) must satisfy."""

    @abstractmethod
    async def get(self, item_id: str) -> Item | None: ...

    @abstractmethod
    async def list(self) -> list[Item]: ...

    @abstractmethod
    async def add(self, item: Item) -> Item: ...

    @abstractmethod
    async def update(self, item: Item) -> Item | None: ...

    @abstractmethod
    async def delete(self, item_id: str) -> bool: ...
