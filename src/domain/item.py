import uuid
from dataclasses import dataclass, field


@dataclass
class Item:
    name: str
    description: str | None = None
    price: float = 0.0
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
