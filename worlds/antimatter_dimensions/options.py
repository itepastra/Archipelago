from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions


class Goal(Choice):
    """
    What is the goal to reach.
    """

    display_name = "Goal"

    option_infinity = 0
    option_eternity = 1
    option_reality = 2


@dataclass
class AntimatterDimensionsOptions(PerGameCommonOptions):
    goal: Goal


option_groups = [OptionGroup("Goal Options", [Goal])]

option_presets = {"infinity": {"goal": Goal.option_infinity}}
