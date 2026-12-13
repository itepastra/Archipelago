from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from .item_tables.achievements import Achievement
from .item_tables.filler import Filler
from .item_tables.item_types import ItemData

if TYPE_CHECKING:
    from .world import AntimatterDimensionsWorld

ITEM_COLLECTIONS = (Achievement, Filler)
ITEM_TABLE: dict[str, ItemData] = {
    str(val): val for col in ITEM_COLLECTIONS for val in vars(col).values() if isinstance(val, ItemData)
}
ITEM_NAME_TO_ID: dict[str, int] = {k: int(v) for k, v in ITEM_TABLE.items()}


class AntimatterDimensionsItem(Item):
    game = "Antimatter Dimensions"


def get_random_filler_item_name(world: AntimatterDimensionsWorld) -> str:
    w = world.random.randrange(100)
    if w < 60:
        return str(Filler.time_boost_5)
    elif w < 90:
        return str(Filler.time_boost_15)
    else:
        return str(Filler.time_boost_60)


def create_item_with_classification(world: AntimatterDimensionsWorld, name: str) -> AntimatterDimensionsItem:
    item_data = ITEM_TABLE[name]

    return AntimatterDimensionsItem(item_data.name, item_data.classification, item_data.id, world.player)


def create_all_items(world: AntimatterDimensionsWorld) -> None:
    itempool: list[Item] = []

    for achievement in (v for v in vars(Achievement).values() if isinstance(v, ItemData)):
        itempool.append(world.create_item(achievement.name))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    number_of_filler = number_of_unfilled_locations - number_of_items

    itempool += [world.create_filler() for _ in range(number_of_filler)]

    world.multiworld.itempool += itempool
