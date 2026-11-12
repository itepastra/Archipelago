from BaseClasses import ItemClassification

from .item_types import Group, ItemData


class Filler:
    time_boost_5 = ItemData("Time Boost 5 Minutes", 10, ItemClassification.filler, groups={Group.ALL, Group.WARP})
    time_boost_15 = ItemData("Time Boost 15 Minutes", 11, ItemClassification.filler, groups={Group.ALL, Group.WARP})
    time_boost_60 = ItemData("Time Boost 60 Minutes", 12, ItemClassification.filler, groups={Group.ALL, Group.WARP})
