from __future__ import annotations

import dataclasses
import math
from bisect import bisect_left
from typing import TYPE_CHECKING, override

from BaseClasses import CollectionState
from rule_builder.field_resolvers import FieldResolver, resolve_field
from rule_builder.rules import And, Rule

from .upgrade_data import UpgradeData, make_upgrade_data

if TYPE_CHECKING:
    from .. import AntimatterDimensionsWorld

from .multipliers import get_buy_10_mult, get_total_mult

BOUNDARIES = [1, 10, 70, 100, 308, 1000, 10000, 100000, 1000000]
MAX_WAIT_TIME_EXPECTED = 600


@dataclasses.dataclass()
class CanReachPartial(Rule["AntimatterDimensionsWorld"], game="Antimatter Dimensions"):
    antimatter_amount: float

    @override
    def _instantiate(self, world: AntimatterDimensionsWorld) -> Rule.Resolved:
        return self.Resolved(self.antimatter_amount, player=world.player, caching_enabled=True)

    class Resolved(Rule.Resolved):
        goal: float

        def _prod_per_sec(self, state: CollectionState) -> float:
            upgrades = make_upgrade_data(state.prog_items[self.player])
            return get_total_mult(self.goal, upgrades) + math.log10(MAX_WAIT_TIME_EXPECTED)

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            print(f"need {self.goal} and can make {self._prod_per_sec(state)} per {MAX_WAIT_TIME_EXPECTED}")
            return self._prod_per_sec(state) > self.goal

        @override
        def item_dependencies(self) -> dict[str, set[int]]:
            return {dep: {id(self)} for dep in UpgradeData.all_deps()}

        @override
        def explain_str(self, state: CollectionState | None = None) -> str:
            if state is None:
                return str(self)
            return f"{self} (can reach 1e{self._prod_per_sec(state):.1f} per {MAX_WAIT_TIME_EXPECTED})"


@dataclasses.dataclass()
class CanGetAntimatter(Rule["AntimatterDimensionsWorld"], game="Antimatter Dimensions"):
    antimatter_amount: float | FieldResolver

    @override
    def _instantiate(self, world: AntimatterDimensionsWorld) -> Rule.Resolved:
        amount = float(resolve_field(self.antimatter_amount, world))
        goals = BOUNDARIES[: bisect_left(BOUNDARIES, amount)] + [amount]
        return And(*(CanReachPartial(goal) for goal in goals)).resolve(world)
