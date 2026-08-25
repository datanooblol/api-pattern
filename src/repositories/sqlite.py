from __future__ import annotations

import aiosqlite

from domain.item import Item
from repositories.base import ItemRepository


class SqliteItemRepository(ItemRepository):
    def __init__(self, db_path: str):
        self._db_path = db_path

    async def init(self) -> None:
        async with aiosqlite.connect(self._db_path) as db:
            await db.execute(
                """
                CREATE TABLE IF NOT EXISTS items (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    price REAL NOT NULL
                )
                """
            )
            await db.commit()

    async def get(self, item_id: str) -> Item | None:
        async with aiosqlite.connect(self._db_path) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute("SELECT * FROM items WHERE id = ?", (item_id,))
            row = await cursor.fetchone()
            return self._to_domain(row) if row else None

    async def list(self) -> list[Item]:
        async with aiosqlite.connect(self._db_path) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute("SELECT * FROM items")
            rows = await cursor.fetchall()
            return [self._to_domain(row) for row in rows]

    async def add(self, item: Item) -> Item:
        async with aiosqlite.connect(self._db_path) as db:
            await db.execute(
                "INSERT INTO items (id, name, description, price) VALUES (?, ?, ?, ?)",
                (item.id, item.name, item.description, item.price),
            )
            await db.commit()
        return item

    async def update(self, item: Item) -> Item | None:
        async with aiosqlite.connect(self._db_path) as db:
            cursor = await db.execute(
                "UPDATE items SET name = ?, description = ?, price = ? WHERE id = ?",
                (item.name, item.description, item.price, item.id),
            )
            await db.commit()
            if cursor.rowcount == 0:
                return None
        return item

    async def delete(self, item_id: str) -> bool:
        async with aiosqlite.connect(self._db_path) as db:
            cursor = await db.execute("DELETE FROM items WHERE id = ?", (item_id,))
            await db.commit()
            return cursor.rowcount > 0

    @staticmethod
    def _to_domain(row: aiosqlite.Row) -> Item:
        return Item(
            id=row["id"],
            name=row["name"],
            description=row["description"],
            price=row["price"],
        )
