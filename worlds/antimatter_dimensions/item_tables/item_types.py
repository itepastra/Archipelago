import enum
from dataclasses import dataclass

from BaseClasses import ItemClassification


class Group(enum.Enum):
    ALL = enum.auto()
    ACHIEVEMENTS = enum.auto()
    WARP = enum.auto()


@dataclass(frozen=True)
class ItemData:
    name: str
    id: int
    classification: ItemClassification = ItemClassification.progression
    groups: set[Group] = set()

    def __str__(self):
        return self.name

    def __int__(self):
        return self.id
