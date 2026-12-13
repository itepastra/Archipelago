from __future__ import annotations

import dataclasses
from bisect import bisect_left
from typing import TYPE_CHECKING, override

from BaseClasses import CollectionState
from rule_builder.field_resolvers import FieldResolver
from rule_builder.rules import Rule
from worlds.antimatter_dimensions.rules.upgrade_data import make_upgrade_data

if TYPE_CHECKING:
    from .. import AntimatterDimensionsWorld

from .multipliers import get_buy_10_mult


@dataclasses.dataclass()
class CanGetAntimatter(Rule["AntimatterDimensionsWorld"], game="Antimatter Dimensions"):
    antimatter_amount: int | FieldResolver

    @override
    def _instantiate(self, world: AntimatterDimensionsWorld) -> Rule.Resolved:
        boundaries = [10, 100, 308, 1000, 10000, 100000, 1000000, 10000000, 100000000, 1000000000, 10000000000]
        prev = bisect_left(boundaries, self.antimatter_amount)
        if prev == 0:
            return self.Resolved(self.antimatter_amount, player=world.player, caching_enabled=True)
        else:
            return CanGetAntimatter(boundaries[prev]).resolve(world) & self.Resolved(
                self.antimatter_amount, player=world.player, caching_enabled=True
            )

    class Resolved(Rule.Resolved):
        antimatter_goal: int

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            ud = make_upgrade_data(state.prog_items[self.player])

            return get_buy_10_mult(self.antimatter_goal, ud)
