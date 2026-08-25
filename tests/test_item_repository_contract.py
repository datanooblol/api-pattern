import pytest
import pytest_asyncio

from repositories.json_file import JsonItemRepository
from repositories.sqlite import SqliteItemRepository
from services.item_service import ItemService


@pytest_asyncio.fixture(params=["sqlite", "json"])
async def service(request, tmp_path):
    if request.param == "sqlite":
        repository = SqliteItemRepository(str(tmp_path / "items.db"))
    else:
        repository = JsonItemRepository(str(tmp_path / "items.json"))
    await repository.init()
    return ItemService(repository)


async def test_create_and_get(service):
    created = await service.create_item("Widget", "desc", 9.99)
    fetched = await service.get_item(created.id)
    assert fetched == created


async def test_get_missing_returns_none(service):
    assert await service.get_item("nonexistent") is None


async def test_list(service):
    await service.create_item("A", None, 1.0)
    await service.create_item("B", None, 2.0)
    items = await service.list_items()
    assert {item.name for item in items} == {"A", "B"}


async def test_update(service):
    created = await service.create_item("Widget", None, 1.0)
    updated = await service.update_item(created.id, "Widget v2", None, 2.0)
    assert updated.name == "Widget v2"
    assert updated.price == 2.0


async def test_update_missing_returns_none(service):
    assert await service.update_item("nonexistent", "X", None, 1.0) is None


async def test_delete(service):
    created = await service.create_item("Widget", None, 1.0)
    assert await service.delete_item(created.id) is True
    assert await service.get_item(created.id) is None
    assert await service.delete_item(created.id) is False


async def test_negative_price_rejected(service):
    with pytest.raises(ValueError):
        await service.create_item("Bad", None, -1.0)
