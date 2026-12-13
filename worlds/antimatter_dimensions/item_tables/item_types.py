import enum
from dataclasses import dataclass

from BaseClasses import ItemClassification


class Group(enum.Enum):
    ALL = enum.auto()
    ACHIEVEMENTS = enum.auto()
    UPGRADES = enum.auto()
    INFINITY_UPGRADES = enum.auto()
    BREAK_INFINITY_UPGRADES = enum.auto()
    ETERNITY_UPGRADES = enum.auto()
    WARP = enum.auto()


@dataclass(frozen=True)
class ItemData:
    name: str
    id: int
    classification: ItemClassification = ItemClassification.progression
    groups: frozenset[Group] = frozenset()

    def __str__(self):
        return self.name

    def __int__(self):
        return self.id
