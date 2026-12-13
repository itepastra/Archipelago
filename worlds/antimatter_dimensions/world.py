from typing import Any, Mapping

from rule_builder.cached_world import CachedRuleBuilderWorld
from worlds.antimatter_dimensions.region_tables import RegionNames
from worlds.AutoWorld import World

from . import items, locations
from . import options as ad_options
from . import regions, rules, web_world


class AntimatterDimensionsWorld(CachedRuleBuilderWorld):
    """
    Antimatter Dimensions is an idle game about ever increasing amounts of antimatter.
    """

    game = "Antimatter Dimensions"

    web = web_world.AntimatterDimensionsWebWorld()

    options_dataclass = ad_options.AntimatterDimensionsOptions
    options: ad_options.AntimatterDimensionsOptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = RegionNames.antimatter_dimensions

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.AntimatterDimensionsItem:
        return items.create_item_with_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict("goal")
