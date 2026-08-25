from __future__ import annotations

import asyncio
import json
import os
from dataclasses import asdict

from domain.item import Item
from repositories.base import ItemRepository


class JsonItemRepository(ItemRepository):
    """Same ItemRepository contract as SqliteItemRepository, backed by a single JSON file."""

    def __init__(self, file_path: str):
        self._file_path = file_path
        # unlike sqlite, a plain read-modify-write JSON file has no built-in
        # concurrency protection, so serialize access ourselves.
        self._lock = asyncio.Lock()

    async def init(self) -> None:
        if not os.path.exists(self._file_path):
            self._write_all([])

    async def get(self, item_id: str) -> Item | None:
        async with self._lock:
            items = self._read_all()
        return next((item for item in items if item.id == item_id), None)

    async def list(self) -> list[Item]:
        async with self._lock:
            return self._read_all()

    async def add(self, item: Item) -> Item:
        async with self._lock:
            items = self._read_all()
            items.append(item)
            self._write_all(items)
        return item

    async def update(self, item: Item) -> Item | None:
        async with self._lock:
            items = self._read_all()
            for index, existing in enumerate(items):
                if existing.id == item.id:
                    items[index] = item
                    self._write_all(items)
                    return item
            return None

    async def delete(self, item_id: str) -> bool:
        async with self._lock:
            items = self._read_all()
            remaining = [item for item in items if item.id != item_id]
            if len(remaining) == len(items):
                return False
            self._write_all(remaining)
            return True

    def _read_all(self) -> list[Item]:
        with open(self._file_path, "r", encoding="utf-8") as f:
            rows = json.load(f)
        return [Item(**row) for row in rows]

    def _write_all(self, items: list[Item]) -> None:
        with open(self._file_path, "w", encoding="utf-8") as f:
            json.dump([asdict(item) for item in items], f, indent=2)
