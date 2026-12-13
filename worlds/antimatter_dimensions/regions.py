from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

from .region_tables import EntranceNames, RegionNames

if TYPE_CHECKING:
    from .world import AntimatterDimensionsWorld


def create_and_connect_regions(world: AntimatterDimensionsWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: AntimatterDimensionsWorld) -> None:
    antimatter_dimension = Region(RegionNames.antimatter_dimensions, world.player, world.multiworld)
    achievements = Region(RegionNames.achievements, world.player, world.multiworld)

    regions = [antimatter_dimension, achievements]
    world.multiworld.regions += regions


def connect_regions(world: AntimatterDimensionsWorld) -> None:
    ad = world.get_region(RegionNames.antimatter_dimensions)
    ach = world.get_region(RegionNames.achievements)

    ad.connect(ach, EntranceNames.antimatter_dimensions_to_achievements)
