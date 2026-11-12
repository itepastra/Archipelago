from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items
from .location_tables.achievements import Achievement
from .location_tables.location_types import LocationData

if TYPE_CHECKING:
    from .world import AntimatterDimensionsWorld

LOCATION_COLLECTIONS = (Achievement,)
LOCATION_TABLE: dict[str, LocationData] = {
    str(val): val for col in LOCATION_COLLECTIONS for val in vars(col).values() if isinstance(val, LocationData)
}
LOCATION_NAME_TO_ID: dict[str, int] = {k: int(v) for k, v in LOCATION_TABLE.items()}


class AntimatterDimensionsLocation(Location):
    game = "Antimatter Dimensions"


def create_all_locations(world: AntimatterDimensionsWorld) -> None:
    create_regular_locations(world)


def create_regular_locations(world: AntimatterDimensionsWorld) -> None:
    pass
