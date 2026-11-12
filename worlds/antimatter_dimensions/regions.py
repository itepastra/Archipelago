from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import AntimatterDimensionsWorld


def create_and_connect_regions(world: AntimatterDimensionsWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: AntimatterDimensionsWorld) -> None:
    antimatter_dimension = Region("Antimatter Dimension", world.player, world.multiworld)


def connect_regions(world: AntimatterDimensionsWorld) -> None:
    pass
