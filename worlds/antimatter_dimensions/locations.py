from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location
from rule_builder.rules import Rule
from worlds.antimatter_dimensions.region_tables import RegionNames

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

    achievement_region = world.get_region(RegionNames.achievements)

    achievement_locations: dict[str, int] = {
        achievement.name: achievement.id
        for achievement in (v for v in vars(Achievement).values() if isinstance(v, LocationData))
    }
    achievement_rules: dict[str, Rule] = {
        achievement.name: achievement.rule
        for achievement in (v for v in vars(Achievement).values() if isinstance(v, LocationData))
    }

    achievement_region.add_locations(achievement_locations)
    for name, rule in achievement_rules.items():
        world.set_rule(world.get_location(name), rule)
