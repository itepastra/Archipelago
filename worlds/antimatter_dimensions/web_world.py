from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

from .options import option_groups, option_presets


class AntimatterDimensionsWebWorld(WebWorld):
    game = "Antimatter Dimensions"

    theme = "grassFlowers"

    tutorials = []

    option_groups = option_groups
    options_presets = option_presets
