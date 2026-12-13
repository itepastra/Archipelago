from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, override

from rule_builder.options import OptionFilter
from rule_builder.rules import CanReachLocation, Has, HasAll, Rule

from .location_tables.achievements import Achievement
from .location_tables.location_types import LocationData
from .options import Goal

if TYPE_CHECKING:
    from .world import AntimatterDimensionsWorld

GAME = "Antimatter Dimensions"


@dataclass()
class CanGoal(Rule[AntimatterDimensionsWorld], game=GAME):
    @override
    def _instantiate(self, world: AntimatterDimensionsWorld) -> Rule.Resolved:
        if world.options.goal.value == Goal.option_infinity:
            return CanReachLocation(Achievement.a21.name).resolve(world)
        elif world.options.goal.value == Goal.option_eternity:
            return CanReachLocation(Achievement.a96.name).resolve(world)
        elif world.options.goal.value == Goal.option_reality:
            return CanReachLocation(Achievement.a141.name).resolve(world)
        raise NotImplementedError


def set_achievement_rules(world: AntimatterDimensionsWorld) -> None:
    for achievement in (v for v in vars(Achievement).values() if isinstance(v, LocationData)):
        world.set_rule(achievement.name, achievement.rule)


def set_all_rules(world: AntimatterDimensionsWorld) -> None:
    set_achievement_rules(world)

    world.set_completion_rule(CanGoal())
