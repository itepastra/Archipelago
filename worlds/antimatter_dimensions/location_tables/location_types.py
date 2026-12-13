from __future__ import annotations

import enum
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from rule_builder.rules import Rule

if TYPE_CHECKING:
    from ..locations import AntimatterDimensionsLocation
    from ..world import AntimatterDimensionsWorld


class Group(enum.Enum):
    ALL = enum.auto()
    ACHIEVEMENTS = enum.auto()


@dataclass(frozen=True)
class LocationData:
    name: str
    id: int
    rule: Rule
    groups: frozenset[Group] = frozenset()

    def __str__(self):
        return self.name

    def __int__(self):
        return self.id
