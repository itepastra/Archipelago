import dataclasses
import math

from .upgrade_data import UpgradeData


def get_buy_10_mult(antimatter: float, upgrades: UpgradeData) -> float:
    total_dim_buys = sum(
        x(antimatter, upgrades)
        for x in [
            dim_1_buy_count,
            dim_2_buy_count,
            dim_3_buy_count,
            dim_4_buy_count,
            dim_5_buy_count,
            dim_6_buy_count,
            dim_7_buy_count,
            dim_8_buy_count,
        ]
    )

    return buy_10_multiplier(upgrades) * total_dim_buys


def buy_10_multiplier(upgrades: UpgradeData):
    mult = 2 + (upgrades.a141 * 0.1) + (upgrades.eternity_challenge_3_reward * 0.72)

    lmult = math.log10(mult)

    lmult += 0.1 if upgrades.infinity_ad_buy_10_mult else 0
    lmult += 0.01 if upgrades.a58 else 0

    return lmult


def dimboost_multiplier(antimatter: float, upgrades: UpgradeData):
    boost = math.log10(
        max(2, 2.5 if upgrades.infinity_dimboost_mult == 1 else 0, 4 if upgrades.infinity_challenge_7_reward else 0)
    )

    boost += math.log10(1.01) if upgrades.a117 else 0
    boost += math.log10(1.5) if upgrades.a142 else 0

    dimboost_count = dimboost_buy_count(antimatter, upgrades)


def get_max_bought(
    base_cost: float, base_increase: float, scaling_threshold: float, cost_scale: float, money: float
) -> float:
    purchases_before_scaling = math.ceil((scaling_threshold - base_cost) / base_increase)
    purchases = math.floor(1 + (money - base_cost) / base_increase)
    if purchases > purchases_before_scaling:
        discriminant = (2 * base_increase + cost_scale) ** 2 - 8 * cost_scale * (
            purchases_before_scaling * base_increase + base_cost
        )
        center = -base_increase / cost_scale + purchases_before_scaling + 0.5
        discrim = discriminant + 8 * cost_scale * money
        purchases = math.floor(center + math.sqrt(discrim) / (2 * cost_scale))

    return purchases


def get_cost_scale(upgrades: UpgradeData) -> float:
    return 10 - upgrades.break_post_infi_dimension_scaling


def dim_1_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(1, 3, 308.25, math.log10(cost_scaling), antimatter)


def dim_2_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(2, 4, 308.25, math.log10(cost_scaling), antimatter)


def dim_3_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(4, 5, 308.25, math.log10(cost_scaling), antimatter)


def dim_4_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(6, 6, 308.25, math.log10(cost_scaling), antimatter)


def dim_5_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(9, 8, 308.25, math.log10(cost_scaling), antimatter)


def dim_6_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(13, 10, 308.25, math.log10(cost_scaling), antimatter)


def dim_7_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(18, 12, 308.25, math.log10(cost_scaling), antimatter)


def dim_8_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(24, 15, 308.25, math.log10(cost_scaling), antimatter)


def dimboost_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    if dim_8_buy_count(antimatter, upgrades) > 2:
        return math.floor(dim_8_buy_count(antimatter, upgrades) - math.log10(15)) + 5
    else:
        return 4
