from pydantic import BaseModel

from domain.item import Item


class ItemCreate(BaseModel):
    name: str
    description: str | None = None
    price: float = 0.0


class ItemUpdate(BaseModel):
    name: str
    description: str | None = None
    price: float = 0.0


class ItemRead(BaseModel):
    id: str
    name: str
    description: str | None = None
    price: float

    @classmethod
    def from_domain(cls, item: Item) -> "ItemRead":
        return cls(id=item.id, name=item.name, description=item.description, price=item.price)
